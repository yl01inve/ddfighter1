ROM = ddfighter1.nes
all: $(ROM)
build/data.inc build/chr.bin: tools/art.py tools/ddsprites.py tools/stages.py tools/assets/fighters
	python3 tools/art.py
$(ROM): src/main.s src/sound.s src/ai.s src/nes.cfg build/data.inc
	mkdir -p build
	ca65 -g src/main.s -o build/main.o -I src -I build --bin-include-dir build
	ld65 -C src/nes.cfg build/main.o -o $@ -Ln build/labels.txt -m build/map.txt
	mkdir -p docs/demo
	cp $(ROM) docs/demo/
test: $(ROM)
	node tools/test.js
clean:
	rm -rf build $(ROM)
