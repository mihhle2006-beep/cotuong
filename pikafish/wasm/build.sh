#!/bin/sh
# Build Pikafish for the browser (WebAssembly, SIMD, threads) into ../../engine/.
# Needs Emscripten (tested with 3.1.6 from Ubuntu: apt-get install emscripten) and a Pikafish
# source checkout: sh build.sh /path/to/Pikafish/src
# The source is copied, patched by patch_uci.py (adds UCIEngine::execute), and main.cpp is
# replaced by wasm_main.cpp. Copy pikafish.nnue (from the Pikafish release) to engine/ yourself.
set -e
SRC=${1:?usage: sh build.sh /path/to/Pikafish/src}
HERE=$(cd "$(dirname "$0")" && pwd)
OUT="$HERE/../../engine"
WORK=$(mktemp -d)
cp -r "$SRC"/. "$WORK"/
rm -rf "$WORK/universal" "$WORK/temp_builds" "$WORK"/*.o "$WORK/main.cpp"
python3 "$HERE/patch_uci.py" "$WORK"
cp "$HERE/wasm_main.cpp" "$WORK/"
cd "$WORK"
FILES=$(find . -name '*.cpp' | sort)
FLAGS="-O3 -std=c++17 -DNDEBUG -funroll-loops -fno-exceptions -DIS_64BIT -DNO_PREFETCH -DUSE_SSE41 -msse4.1 -DUSE_SSSE3 -mssse3 -DUSE_SSE2 -msse2 -pthread -msimd128 -DUSE_POPCNT -DUSE_SLOPPY_ATOMICS -DZSTD_DISABLE_ASM -DARCH=wasm32"
for f in $FILES; do
  o="obj/$(echo "$f" | sed 's|^\./||; s|/|_|g; s|\.cpp$|.o|')"
  mkdir -p obj
  echo "$o: $f"
done > obj.list
cat obj.list | while IFS=': ' read -r o f; do printf '%s\n' "em++ $FLAGS -c $f -o $o"; done > cmds.txt
xargs -P "$(nproc)" -I{} sh -c '{}' < cmds.txt
em++ $FLAGS obj/*.o -o pikafish.js \
  -sEXIT_RUNTIME=0 -sALLOW_MEMORY_GROWTH=1 -sINITIAL_MEMORY=64MB -sMAXIMUM_MEMORY=1GB -sTOTAL_STACK=3MB \
  -sPTHREAD_POOL_SIZE='Math.max(1,Math.min(6,((self.navigator&&navigator.hardwareConcurrency)||2)-1))+1' \
  -sENVIRONMENT=web,worker -sFORCE_FILESYSTEM=1 \
  -sEXPORTED_FUNCTIONS=_main,_uci_command,_free -sEXPORTED_RUNTIME_METHODS=ccall \
  --pre-js "$HERE/pre.js"
mkdir -p "$OUT"
cp pikafish.js pikafish.wasm pikafish.worker.js "$OUT"/
ls -l "$OUT"
cd /
rm -rf "$WORK"
