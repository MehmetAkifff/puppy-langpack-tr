# Puppy Linux Türkçe çeviri sözlüğü ve kuralları

## Üslup
- Resmi "siz" kipi: "Seçin", "Girin", "Lütfen bekleyin". Asla "seç", "gir" gibi senli emir kipi yok.
- Düğme ve menü etiketleri kısa ve isim/mastar: "Kaydet", "Uygula", "Kapat", "Göz At".
- Başlık büyük harfi: kaynak Title Case ise Türkçede de her kelime büyük ("Güvenlik Duvarı Açık"). Cümle ise sadece ilk harf.
- Türkçe büyük/küçük harf: i -> İ, ı -> I. "İptal", "İleri", "Bilgi".
- Em-dash (—) ve en-dash (–) KESİNLİKLE YASAK. Virgül, nokta ya da iki nokta kullanın.
- Doğal Türkçe yazın, kelime kelime değil. Ama anlamı değiştirmeyin, bilgi eklemeyin/çıkarmayın.

## Değişmeyecekler (aynen korunacak)
- printf biçimleri: %s %d %i %%; sayıları ve sıraları AYNI kalmalı.
- Kabuk değişkenleri: $VAR, ${VAR}, $(...), `...` aynen.
- Pango/gtkdialog/HTML etiketleri: <b>, </b>, <i>, <span ...>, <u>, <big>, <tt>, &amp; vb. Etiket sayısı ve türü aynı.
- \n ve \t sayıları aynı. Başta/sonda boşluk varsa korunur. Sonda ":" varsa Türkçede de ":" ile bitmeli.
- Mnemonic alt çizgi: "_File" gibi; çeviride de bir harfin önünde tek "_" olmalı ("_Dosya").
- Komut adları, dosya yolları, seçenek adları, paket adları, boot parametreleri (pfix=ram, pkeys=), değişken benzeri büyük harf kelimeler (PUPMODE, DISTRO_SPECS), program adları (Rox Filer, JWM, gtkdialog, Xorg, Puppy, PPM, SFS, PET, GRUB, Syslinux) çevrilmez.
- Tek kelimelik İngilizce teknik kimlik gibi görünen msgid'ler (örn. "vesa", "ext4", "md5") aynen kopyalanabilir.

## Terimler
| İngilizce | Türkçe |
|---|---|
| savefile / save file | kayıt dosyası |
| savefolder / save folder | kayıt klasörü |
| save layer | kayıt katmanı |
| personal storage | kişisel depolama |
| session | oturum |
| frugal install | frugal kurulum |
| full install | tam kurulum |
| live CD | canlı CD |
| boot / bootup | açılış (isim), önyükleme (bootloader bağlamı) |
| bootloader / boot manager | önyükleyici / önyükleme yöneticisi |
| reboot / restart | yeniden başlat |
| shutdown / power off | kapat / bilgisayarı kapat |
| kernel | çekirdek |
| module | modül |
| driver | sürücü (aygıt sürücüsü) |
| drive (disk) | sürücü / disk |
| partition | bölüm |
| mount / unmount | bağla / bağlantıyı kes (ayır) |
| mount point | bağlama noktası |
| filesystem | dosya sistemi |
| format (disk) | biçimlendir |
| device | aygıt |
| USB stick / flash drive | USB bellek |
| package | paket |
| PET package | PET paketi |
| install / uninstall / remove | kur / kaldır |
| dependency | bağımlılık |
| repository / repo | depo |
| download | indir |
| update / upgrade | güncelle / yükselt |
| network | ağ |
| interface (network) | arayüz |
| wireless / wifi | kablosuz / Wi-Fi |
| connection / connect / disconnect | bağlantı / bağlan / bağlantıyı kes |
| firewall | güvenlik duvarı |
| proxy | vekil sunucu (proxy) |
| desktop | masaüstü |
| window manager | pencere yöneticisi |
| taskbar / tray | görev çubuğu / sistem tepsisi |
| wallpaper | duvar kâğıdı |
| theme | tema |
| icon | simge |
| font | yazı tipi |
| screen / display / monitor | ekran / görüntü / monitör |
| resolution | çözünürlük |
| keyboard layout | klavye düzeni |
| mouse | fare |
| sound card | ses kartı |
| printer | yazıcı |
| wizard | sihirbaz |
| setup | kurulum (kurmak), ayar (yapılandırma) |
| settings / preferences | ayarlar / tercihler |
| configure | yapılandır |
| default | varsayılan |
| option / options | seçenek / seçenekler |
| advanced | gelişmiş |
| file / folder / directory | dosya / klasör / dizin |
| path | yol |
| browse | göz at |
| select / choose | seçin |
| enter (text) | girin / yazın |
| click / right-click / drag and drop | tıklayın / sağ tıklayın / sürükleyip bırakın |
| log / logging | günlük / günlük kaydı |
| error / warning / notice | hata / uyarı / bildirim |
| failed | başarısız / ...namadı |
| done / finished | tamam / bitti |
| please wait | lütfen bekleyin |
| OK / Cancel / Apply / Close / Quit / Exit | Tamam / İptal / Uygula / Kapat / Çık / Çıkış |
| Yes / No / Back / Next / Finish | Evet / Hayır / Geri / İleri / Bitir |
| Help / About | Yardım / Hakkında |
| Save / Load / Open / Delete / Edit | Kaydet / Yükle / Aç / Sil / Düzenle |
| Add / Remove / Refresh / Reload | Ekle / Kaldır / Yenile / Yeniden Yükle |
| playlist / track / album / artist | çalma listesi / parça / albüm / sanatçı |
| burn (disc) | yaz (diske yaz) |
| root (user) | root |
| password | parola |
