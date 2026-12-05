// Browser entry point for Pikafish compiled with Emscripten.
// Replaces src/main.cpp: instead of reading UCI commands from stdin, the page sends one
// command at a time through uci_command(). Engine output goes line by line to Module.onLine
// on the main runtime thread without blocking the search threads.
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <memory>
#include <streambuf>
#include <string>
#include <utility>

#include <emscripten.h>

#include "misc.h"
#include "position.h"
#include "tune.h"
#include "uci.h"

using namespace Stockfish;

namespace {

class LineBuf: public std::streambuf {
    std::string line;
    void        emit() {
        char* p = strdup(line.c_str());
        line.clear();
        MAIN_THREAD_ASYNC_EM_ASM({ Module['onLine'](UTF8ToString($0)); _free($0); }, p);
    }

   protected:
    int overflow(int c) override {
        if (c == EOF)
            return 0;
        if (c == '\n')
            emit();
        else
            line.push_back(char(c));
        return c;
    }
    std::streamsize xsputn(const char* s, std::streamsize n) override {
        for (std::streamsize i = 0; i < n; ++i)
            overflow((unsigned char) s[i]);
        return n;
    }
    int sync() override { return 0; }
};

LineBuf                    lineBuf;
std::unique_ptr<UCIEngine> uci;

}  // namespace

int main() {  // no arguments: Emscripten then exports it as _main
    static char  name[] = "pikafish";
    static char* argv[] = {name, nullptr};
    std::cout.rdbuf(&lineBuf);
    std::cerr.rdbuf(&lineBuf);
    std::cout << engine_info() << std::endl;
    auto cli = CommandLine(1, argv);
    uci      = std::make_unique<UCIEngine>(std::move(cli));
    Tune::init(uci->engine_options());
    MAIN_THREAD_ASYNC_EM_ASM({ Module['onEngineReady'](); });
    return 0;  // the runtime stays alive (EXIT_RUNTIME=0)
}

extern "C" EMSCRIPTEN_KEEPALIVE void uci_command(const char* cmd) {
    if (uci)
        uci->execute(cmd);
}
