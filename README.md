# Puppy Linux Turkish language pack (langpack_tr)

Turkish translations for Puppy Linux (woof-CE) tools, packaged as a PET.

**Download:** see [Releases](../../releases). Current: `langpack_tr-20261205.pet`

## What is inside
- `/usr/share/locale/tr/LC_MESSAGES/*.mo`: Turkish translations for 111 gettext domains (about 4,650 strings), covering quicksetup, network-wizard, frisbee, sfs_load, the Puppy Package Manager (petget), puppyinstaller, xorgwizard, shutdownconfig, jwm_config, pmusic, pburn, bootmanager and more.
- `/lib/keymaps/trq.gz`: Turkish Q console keymap, built from kbd 2.10.0 source with `loadkeys -u -b qwerty/trq.map | gzip -9n` (tarball from cdn.kernel.org, sha256 `6e5ca4f8d76ee9e3a8db700b667f13e12aac9933828a64e1aaad93d26be9b479`). The same file is in woof-CE PR #4478.
- `/lib/keymaps/trf.gz`: Turkish F console keymap. kbd's own F map is buggy (the ü key gives `g`), so this one is Alpine `kbd-bkeymaps` `tr/tr-f.bmap.gz`, which is generated from xkeyboard-config.

No executables or install scripts. Only translation files and keymaps.

## Install
1. Download the `.pet` and click it (or `petget langpack_tr-20261205.pet`).
2. Set the locale to `tr_TR.UTF-8` in **Menu > Setup > Puppy Setup (quicksetup) > Country**, or boot with `plang=tr_TR.UTF-8 pkeys=trq`.
3. Restart X (or reboot).

Tested against the current woof-CE `testing` scripts. Should work on any woof-CE based Puppy (BookwormPup, TrixiePup and others).

## Build from source
```sh
./build.sh            # version defaults to today's date
./build.sh 20261201   # explicit version
```
Needs `msgfmt` (gettext), `tar`, `gzip`, `md5sum`.

## Contributing
Corrections are welcome as issues or pull requests. Edit `po/<domain>.tr.po`, then run `python3 tools/check.py po/<domain>.tr.po`; it checks that printf formats, shell variables, markup and newlines are unchanged. Terminology is in `tools/GLOSSARY.md`.

Related woof-CE pull request (boot-time keyboard and initrd messages): https://github.com/puppylinux-woof-CE/woof-CE/pull/4478

Forum thread: https://forum.puppylinux.com/viewtopic.php?t=17805

---

# Puppy Linux Türkçe dil paketi

Puppy Linux araçlarının Türkçe çevirisi. Kurulum: Releases bölümünden `.pet` dosyasını indirip tıklayın, sonra Puppy Setup'tan ülke/dil olarak `tr_TR.UTF-8` seçin ya da açılışta `plang=tr_TR.UTF-8 pkeys=trq` kullanın. Klavye için Türkçe Q (`trq`) ve F (`trf`) düzenleri pakette.

Hata gördüğünüz çeviriler için issue ya da pull request açabilirsiniz.

## License
GPL-2.0, same as woof-CE. Keymaps: GPL-2.0-or-later (kbd).
