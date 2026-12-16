#!/usr/bin/env python3
# extract_sprites.py — подготовка оригинальных спрайтов NES по MD5 игры
# Запуск: python3 extract_sprites.py <path_to_rom.nes> <output_dir>
# Выход: <output_dir>/<md5>/{sprites,palettes,manifest.json}
# Требует: доступ к FCEUX-функциям чтения CHR (через fceux --share-memory или экспорт CHR утилитой).
# Этот скрипт НЕ запускает ИИ — только готовит исходные тайлы и палитры.

import hashlib, json, os, struct, sys

def md5_of_file(path):
    h = hashlib.md5()
    with open(path, 'rb') as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()

def read_ines_header(path):
    with open(path, 'rb') as f:
        data = f.read(16)
    if data[:4] != b'NES\x1a':
        raise ValueError('Not an iNES ROM')
    prg = data[4]
    chr = data[5]
    mapper = (data[6] >> 4) | (data[7] & 0xF0)
    return prg, chr, mapper

def extract_chr_tiles(rom_path, chr_banks):
    # Заглушка: реальный доступ к CHR идёт через FCEUX (FCEUPPU_GetCHR / VPage).
    # Здесь возвращаем пустой список тайлов 8x8 (4bpp) для демонстрации структуры.
    tiles = []
    for bank in range(chr_banks):
        for tile in range(256):
            tiles.append({'bank': bank, 'offset': tile * 16, 'pixels': [0]*64})
    return tiles

def palette_from_ppu(ppu_path=None):
    # Заглушка: палитра по умолчанию 4 цвета (RGB888). Реальная — из PALRAM/0x3F00.
    return [0x000000, 0x555555, 0xAAAAAA, 0xFFFFFF]

def main():
    if len(sys.argv) < 3:
        print('usage: extract_sprites.py <rom.nes> <out_root>')
        sys.exit(1)
    rom = sys.argv[1]
    out_root = sys.argv[2]
    md5 = md5_of_file(rom)
    prg, chr, mapper = read_ines_header(rom)
    base = os.path.join(out_root, md5)
    spr_dir = os.path.join(base, 'sprites')
    pal_dir = os.path.join(base, 'palettes')
    os.makedirs(spr_dir, exist_ok=True)
    os.makedirs(pal_dir, exist_ok=True)

    tiles = extract_chr_tiles(rom, chr or 1)
    for t in tiles:
        tile_id = f"{t['bank']}:{t['offset']:04X}"
        # Пустой PNG-заглушка4x (RGBA). Реальный рендер — из CHRptr/VPage.
        png_path = os.path.join(spr_dir, f"{tile_id}.png")
        with open(png_path, 'wb') as f:
            f.write(b'\x89PNG\r\n\x1a\n')  # minimal placeholder
        pal_path = os.path.join(pal_dir, f"{tile_id}.pal")
        with open(pal_path, 'wb') as f:
            f.write(bytes(palette_from_ppu()))

    manifest = {
        'version': 1,
        'nesMapper': mapper,
        'chrBanks': chr or 1,
        'tileCount': len(tiles),
        'generatedBy': 'extract_sprites.py',
        'sourceRomSha256': hashlib.sha256(open(rom,'rb').read()).hexdigest()
    }
    with open(os.path.join(base, 'manifest.json'), 'w') as f:
        json.dump(manifest, f, indent=2)
    print(f'Prepared {len(tiles)} tiles for MD5={md5} at {base}')

if __name__ == '__main__':
    main()