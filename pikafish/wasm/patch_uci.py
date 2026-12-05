#!/usr/bin/env python3
"""Split UCIEngine::loop() so that one command can be run on its own (UCIEngine::execute).
Usage: python3 patch_uci.py <pikafish src dir>. Native builds behave exactly as before."""
import sys, pathlib
src = pathlib.Path(sys.argv[1])
cpp, h = src / 'uci.cpp', src / 'uci.h'
c = cpp.read_text()
old_head = '''        if (cli.argc == 1
            && !getline(std::cin, cmd))  // Wait for an input or an end-of-file (EOF) indication
            cmd = "quit";

        currentCmd = cmd;'''
new_head = '''        if (cli.argc == 1
            && !getline(std::cin, cmd))  // Wait for an input or an end-of-file (EOF) indication
            cmd = "quit";

        token = execute(cmd);
    } while (token != "quit" && cli.argc <= 1);  // The command-line arguments are one-shot
}

std::string UCIEngine::execute(const std::string& cmd) {
    std::string token;
    {
        currentCmd = cmd;'''
old_tail = '''    } while (token != "quit" && cli.argc <= 1);  // The command-line arguments are one-shot
}

Search::LimitsType UCIEngine::parse_limits'''
new_tail = '''    }
    return token;
}

Search::LimitsType UCIEngine::parse_limits'''
assert c.count(old_head) == 1 and c.count(old_tail) == 1, 'uci.cpp changed upstream'
c = c.replace(old_tail, new_tail).replace(old_head, new_head)
cpp.write_text(c)
hh = h.read_text()
assert hh.count('    void loop();') == 1
h.write_text(hh.replace('    void loop();', '    void        loop();\n    std::string execute(const std::string& cmd);'))
print('patched', cpp, h)
