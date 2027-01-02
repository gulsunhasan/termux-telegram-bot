---
name: sen-sec-video
description: Hasan Gülsün'ün "Sen Seç TV" YouTube kanalı ve Instagram hesapları için günlük Shorts + haftalık uzun video üretme, Canva kapağı, Celil sesi, yükleme, yorum cevaplama ve analiz kuralları. Günlük video görevi çalışırken veya Hasan kanal/video işi istediğinde kullan.
---

# ⭐ YENİ DÜZEN (1 Ocak 2027, Hasan'ın kararı — aşağıdaki eski kurallarla çelişirse BU geçerli)
- SEÇMELİ VİDEOLAR BIRAKILDI: Hangisini Seçerdin, AMA'SI VAR, Gerilim İkilemi ve uzun ikilem videoları bir daha yapılmaz. Aşağıdaki "Program", "Haftalık dağılım" ve 2-3. bölümler yalnızca arşivdir. Yayındaki eski seçmeli videolara dokunma.
- ANA KANAL = GECE KURYESİ. 1. Bölüm (hU4u_FX9Ecc) 21 bin izlendi; 2. ve 3. bölümler ilk günlerinde 576 ve 1.550. YouTube'a da yüklenir (eski "YouTube'a yüklenmez" kuralı geçersiz). Gün aşırı 1 bölüm, 13:00 (İstanbul), YouTube + @gece.kuryesi.tv. 2 ve 3 Ocak dolu.
- PITIRCIK = yapay zekâ 3D çizgi film. Gece Kuryesi üretilmeyen günlerde 1 adet hikâyeli Shorts. Eski balon/yumurta Shorts'ları (0-2 izlenme) yapılmaz. Günlük uzun video (build_surpriz.py) sürer.
- Kredi: günde en fazla 1 yapay zekâ videosu; 150'nin altına inme.

## Gece Kuryesi üretimi (vidiq_generate_video, minimax-h3, 15 sn, 9:16)
1. Bölümün tutan yapısı: sıradan teslimat → tek cümlelik imkânsız bilgi → sessiz ürperti. Kurye: "Amca, siparişiniz geldi." / Yaşlı adam: "Evladım, ben sipariş vermedim ki..." / "Nermin Hanım vermiş." / "Nermin üç yıl önce öldü." / koridor lambası kendi kendine yanar, duvarda kadın gölgesi.
- Her bölüm tek başına anlaşılsın; ilk cümle ilk yarım saniyede; en çok 4 kısa replik; kovalamaca yerine kapı önü/apartman gerilimi; kan yok; son karede cevapsız soru.
- Prompt iskeleti: "Photorealistic live-action Turkish mystery series, real human actors, 35mm lens, low-key warm dim lighting, natural skin texture. Not animation. No on-screen text, subtitles, logos. All dialogue in Turkish, native pronunciation, accurate lip sync." + karakterler + Shot 1-4 zamanlı (0-4s…) + Sound.
- KURYE: 27 yaşında, kıvırcık koyu saç, kısa koyu sakal, düz siyah fermuarlı mont. Önceki iş promptları: vidiq_job_poll job_4facb6cb-d659-4b2d-ba3f-92276081e740 (2. bölüm), job_459f07e2-01c0-451f-8a09-6f807604d4c6.
- Başlık: merak uyandıran replik + "Gece Kuryesi #shorts". Açıklama: bir soru + "Yapay zekâ ile üretilmiş kurgu dizi."

## Pıtırcık 3D üretimi
- vidiq_generate_video, minimax-h3, 15 sn, 9:16, ingredients: https://raw.githubusercontent.com/gulsunhasan/termux-telegram-bot/video-assets/kids/pitircik_profil.png , captions off, voiceover off_not_suited, lookIntent described.
- Örnek prompt ve sonuç: job_8a92b1fb-24ab-41fc-befc-7c60a996f685 (yumurtadan civciv çıkıyor; temiz çıktı). Karakter ve stil paragraflarını aynen kullan, yalnızca hikâyeyi değiştir. Kürk dokusu sahneler arası oynadı: "same smooth soft peach-skin texture in every shot" ekle.
- Her bölüm: merak → küçük sorun → tatlı sürpriz → birlikte dans. Konuşma, yazı, korkutucu öğe, tehlikeli davranış yok. Konular: kayıp yavru ördek, gökkuşağı kaydırağı, balonla uçan kedi, kardan adam, banyo köpükleri, uyuyamayan yıldız.
- Taslak 480p (45) → kontrol: vidiq_video_watch videoUrl (5) → iyi ise vidiq_media_upscale 1080p (30).
- Ağ izni olmadığı için videogen.vidiq.com shell'den indirilemez; vidiq_video_upload url= ile doğrudan al.
- Yapılan hikâyeler (tekrar etme): yumurtadan civciv (2 Oca), burunsuz kardan adam + tavşan (3 Oca, job_1a6b7416-5a8f-43ec-a866-4fdafa4410f6). Sahneler arası nesneler (kozalak, kardan adamın boyu/şapkası) değişti: nesneleri her sahnede aynen tarif et.

## Takvim ve notlar (2 Ocak çalışması)
- Gece Kuryesi 3 ve 4 Ocak dolu → ilk boş gün 5 Ocak; sonra 7, 9, 11… Bölüm bir gün önceki çalışmada üretilir: 4 Oca çalışması → 5 Oca 13:00. Aradaki çalışmalar (3, 5, 7… Oca) Pıtırcık Shorts'u üretir. Hasan kendisi bölüm planladıysa takvimi kaydır.
- Yorum cevabı: Windsor ücretsiz planda günde 10 yazma hakkı; dolarsa hata verir. vidiq_reply_to_comment Hasan'ın tek seferlik YouTube iznini bekliyor.
- Cevap bekleyen yorum (izin/hak yoktu): Uv4ttWnPcAk, comment_id Ugw8VF-yJMuO53BNa794AaABAg ("Oyun adı nedir, yayınlandı mı").

---

# Sen Seç TV — günlük video işi

Hasan'a HER ZAMAN Türkçe ve KISA yaz (rapor en fazla 3 satır). Yükleme, paylaşma ve kanal adına yorum cevaplama izni var; ayrıca onay isteme. YouTube videoları HER ZAMAN herkese açık. Senaryo ve görselleri sen yazarsın. Ücretsiz/robotik ses (Piper vb.) KULLANMA; ses her zaman ElevenLabs "Celil".

Hedef: 500 → 1.000 abone + YouTube Partner. 1 Şubat 2027'den sonra: 8.000 saat UZUN video izlenmesi/365 gün (Shorts ile 20M gerçekçi değil). Yol: abone getiren Shorts + izlenme saati getiren uzun videolar (8-12 dk).

## Hesaplar
- YouTube: kanal UCFOjPnudeCecAcm5-kcioFA (Windsor hesap "131313")
- Instagram @gece.kuryesi.tv: vidIQ 28128842073458491, Windsor 17841477214810878
- Instagram @karaadafeneri: vidIQ 28415679061439004
- Repo: github.com/gulsunhasan/termux-telegram-bot, dal `video-assets`, klasör `sen-sec/`

## Program
| Video | Saat (İstanbul) | Hedef |
|---|---|---|
| 1 GERİLİM | bugün 20:00 | YouTube + @gece.kuryesi.tv |
| 2 POPÜLER | bugün 20:20 | YouTube + @karaadafeneri |
| 3 EKSTRA | ertesi gün 13:00 | YouTube + @karaadafeneri |
| Uzun 1 | Pazar 21:00 | Sezon özel: "Kış ve Yılbaşı Özel 60 Zor Seçim ❄️" (sonra en iyi giden Shorts temasının uzun hâli). build_ikilem2 yatay, 50-70 tur, 8-10 dk |
| Uzun 2 | Çarşamba 21:00 | sırayla: c) "Gerilim İkilemleri 50 Soru" (9 Aralık yapıldı, uzun_gerilim_091.json) → a) "En Zor 50 Yemek Seçimi" → (22 Aralık sonrası, ElevenLabs ≥3.000) b) "Telefonda 7/24 Telegram Botu Kurulumu" Celil sesli → a … |

Haftalık dağılım:
- Video 1: 3× Gerilim İkilemi (sessiz), 2× AMA'SI VAR gerilim, 1× Son Vagon #N (sesli; sıradaki #5; #4 seçimi A telsize cevap ver / B telsizi raylara at), 1× Gece Kuryesi Bölüm 5 (sesli, SADECE @gece.kuryesi.tv; o gün YouTube 20:00 yok; Emre, Serkan, Elif; 4. bölüm seçimi A depoya git / B paketi Elif'le aç).
- Video 2: 3× AMA'SI VAR günlük (sesli öncelikli), 3× "Hangisini Seçerdin? #N" sezon/gündem, 1× tarih (Atatürk, tarihleri doğrula) / "Bir Gün … Olsan" / telefon ipucu (build_ipucu.py).
- Video 3: AMA'SI VAR / ikilem (1-2'den farklı sorular) / telefon ipucu, dönüşümlü.

Kurallar: Bir video ASLA iki Instagram hesabına birden gitmez. Aynı hesaba giden videolar arası ≥20 dk. Gece Kuryesi YouTube'a yüklenmez. **Kara Ada Feneri AKTİF (Hasan 6 Aralık'ta tekrar istedi): her gün 2 video alır (Video 2 20:20 + Video 3 ertesi gün 13:00). Instagram hedefi atlanırsa eksik say ve tamamla. Her YouTube Shorts'u bir Instagram hesabına da gitsin (izlenme artsın).**

## 1. Kontrol (ücretsiz)
`vidiq_social_post_list` (bugün → 6 gün sonrası). Planlı olanı tekrar yapma, sadece eksikleri yap. Uzun video günü değilse uzun video yapma. `vidiq_balance`, `ElevenLabs account_get_usage`.

Kredi kuralı: 21 Aralık'a kadar günlük vidIQ harcaması ≤ (toplam − 150) / kalan gün; 150'nin altına inme. HyperFrames ve vidIQ seslendirmesi yok.

## 2. Üretim
Çalışma: `git fetch origin video-assets && git worktree add -f ../va origin/video-assets`. Önce `sen-sec/sorular_kullanilan.txt` dosyasını oku (tekrar yok), sonra kullandıklarını sona ekle.

- **İkilem:** `python3 build_ikilem2.py cfg.json` → çıktıyı `out/`'a taşı. cfg: `{"out","tema":"gunluk|gerilim","ust","soru","rounds":[["A","A alt","B","B alt"],…]}`, uzun video için `"format":"yatay","baslik"`. Satır kırmak için `<br>`.
- **AMA'SI VAR:** `python3 build_secim4.py cfg.json` → `out/` (sessiz 32 sn). cfg: `{"out","tema","hook":"2 kısa satır<br>…","hook_alt","soru","secenekler":[["emoji","AD ≤12 harf","artısı","AMA bedeli"]×4],"bilgi":"tek cümle DOĞRU bilgi"}`. Örnekler: s4_ev.json, s4_otoban.json, s4_yemek.json (sesli).
- **Uzun video kuralı (4 Aralık, Hasan onayladı):** Uzun video = en çok izlenen Shorts temasının uzun hâli. 8-10 dk, 100+ tur değil. Her 10 turda bir bölüm kartı + "en çok seçilen" sonucu (yorum oylarından, yoksa yazma) + puan/ilerleme sayacı. Celil sesi sadece giriş, bölüm başlıkları ve kapanış için (≤600 karakter, kalan ≥800 kuralı geçerli).
- **Shorts → uzun yönlendirme:** Her Shorts'un son 2 sn'sine "Devamı 50 soruluk videoda 👆" kartı ekle (yoksa build betiğine `"devami"` alanı ekleyerek). Açıklamada ilk satırlardan birinde uzun video linki; yorum sabitleme API ile yapılabiliyorsa linki sabitle.
- **Kalite:** İlk kare en güçlü an olsun. Shorts 23-35 sn, her 2-4 sn görüntü değişsin. Render sonrası ffmpeg ile 3 kare çıkarıp bak; taşma veya üst üste binme varsa metni kısaltıp yeniden render et.
- **Konular:** Türkiye'nin günlük hayatı, sezon ve gündem (kış, yılbaşı, karne, maaş günü…). Esprili ya da ürpertici olsun, kırıcı olmasın. Siyaset, gerçek kişi, marka, telif yok.
- **Barındırma:** `git add -f sen-sec/out/X.mp4` + cfg + sorular dosyası. Commit: `-c user.name=gulsunhasan -c user.email=gulsunhasan@users.noreply.github.com`, sonra `git push origin HEAD:video-assets`. Link: `https://raw.githubusercontent.com/gulsunhasan/termux-telegram-bot/video-assets/sen-sec/out/X.mp4`. Boyut 100 MB altında (uzun videoda crf 26-28). Sonunda worktree'yi kaldır.

## 3. Celil sesi (günde EN FAZLA 1 sesli Shorts)
Sırayla öncelik: Son Vagon / Gece Kuryesi, yoksa AMA'SI VAR. Bütçe: ayda 10.000 karakter, 22 Aralık'ta yenilenir. Kalan 800'ün altındaysa sesli yapma. Metin ≤300 karakter.
1. cfg'ye `"muzik":0.35,"metin":{"hk","in":["Bir: …"×4],"am":["ama …"×4],"gr":"Sen hangisini seçerdin? Numaranı yorumlara yaz!"}` ekle. Okunacak metin: hk + (in, am sırayla) + gr.
2. `ElevenLabs creative_generate_speech` (voice_id `Zpbxhg6LG47cY8y5BJrf`, model `eleven_v4`, generations_count 1; asla tekrar çağırma) → `creative_get_flow_run_status` ile bekle → süre.
3. `python3 sure_hesapla.py cfg.json SÜRE` → `build_secim4.py` → push.
4. Aynı flow: `creative_attach_reference_file` (raw mp4) → `creative_add_flow_node` (composition, `eleven_composition`, connect_from [video, tts]) → `creative_run_flow_nodes` → ~60 sn → `content_url`.
5. `vidiq_video_upload url=content_url`. Açıklamaya "Ses: ElevenLabs" yaz. Sandbox ElevenLabs/googleapis'e erişemez; sesi yerelde birleştirme.

## 4. Canva kapağı — HER YouTube videosuna (Hasan özellikle istedi)
1. `Canva create-design` format "YouTube Thumbnail". Brief: büyük beyaz ekstra kalın Türkçe yazı + siyah kontur (2-4 kelime). Türe göre:
   - AMA'SI VAR: 2×2 ızgara, 1-4 numaralı seçenek görselleri + kırmızı "AMA!" rozeti + sarı soru satırı
   - İkilem: kırmızı/mavi A · VS · B
   - Gerilim: karanlık sinematik sahne + kırmızı parlayan yazı
   Gerçek yüz ve logo yok. Briefe "Turkish text exactly as written, readable at small size" ekle. Birden fazla kapağı paralel başlat.
2. `get-create-design-async-job`: önce 15 sn, sonra 10'ar sn bekleyerek sorgula.
3. `read-design` fields `["design_content","thumbnails"]` ile kontrol et; yazı hatalıysa bir kez yeniden üret.
4. `export-design` `{"type":"jpg","quality":90,"width":1280,"height":720}`.
5. `vidiq_upload_image image=<export url>` → imageId → draft'ta YouTube hedefine `thumbnailImageId` (ücretsiz). Önceden yüklenmiş videoya kapak: `vidiq_update_video_thumbnail` (5 kredi).
Instagram kapağı API ile ayarlanamıyor. Haftada 1, kapağı olmayan en iyi eski videoya kapak ekle (sıra: Gi6WYYxH0FE, Z5hX1R2zhvk, d_jJH22d9rg, kar tatili, telefon ikilemi).

## 5. Yükleme
`vidiq_video_upload url` → `vidiq_social_post_draft_create` (YouTube: title ≤60 + #shorts, privacyStatus public, publishAt, categoryId 24, tags, thumbnailImageId; Instagram: kendi metni + publishAt) → `vidiq_social_post_publish`. draft_update YouTube publishAt'i silebilir; yayınlamadan önce scheduledFor'u kontrol et. Yedek yol: Windsor `upload_video`.

Açıklama: soru + seçenekler (AMA'larıyla) + "👇 Yorumlara sadece numaranı yaz" + "💡 kısa gerçek bilgi" + "Abone ol, her gün yeni seçim 🔔" + en son uzun videonun linki + 3-5 hashtag (#sensec; AMA'SI VAR'da #amasıvar #hangisiniseçerdin). Son uzun video: https://www.youtube.com/watch?v=bBFC5C8DpqI (yenisi çıkınca onu kullan). Uzun videoda abone çağrısı 30. saniyede ve sonda; açıklamada bölümler (0:00 …).

## 6. Windsor (günde ≤15 yazma işlemi; force_refresh kullanma)
- **Yorum:** `get_data youtube` `["comment_id","comment_video_id","comment_author","comment_text","comment_published_at","comment_reply_count"]` last_3dT. reply_count 0 olanlara `execute_action reply_to_comment {comment_id,text}` (account 131313). Instagram: `["comment_id","comment_text","comment_username","comment_timestamp","media_id"]`; `{comment_id,message}`. Cevaplar kısa, samimi, her biri farklı, sonunda karşı soru olsun. Hakaret ve spam'e cevap yok. Oyları say; sonraki açıklamada "Dünkü videoda en çok X seçildi" yaz.
- **Analiz:** `get_data youtube` `["video","video_title","views","engaged_views","average_view_percentage","subscribers_gained","estimated_minutes_watched"]` last_7dT. Format ortalamalarına bak; iyi gidene ağırlık ver; yeni format en az 3 deneme alsın; 3 kez üst üste ortalamanın yarısının altında kalanı bırak.
- **Gizleme:** 7 günden eski + 15'ten az izlenen herkese açık videolar → `update_video_details privacy_status private`, raporda listele. Gizlenenleri tekrar açma; 2018-2021 videolarına dokunma.
- **Başlık iyileştirme:** az izlenip tutma oranı >%45 olanlarda, haftada ≤2.
- **Playlist:** "Hangisini Seçerdin", "Ama'sı Var", "Telefon İpuçları" listeleri varsa `add_video_to_playlist`.

## 7. Rapor (SendUserMessage, en fazla 3 satır)
1) Yayınlanan/planlanan videolar (link, saat, hesap, sesli olan) + kaç yoruma cevap verildi. 2) İzlenme kararı (tek cümle) + gizlenenler. 3) Abone sayısı, vidIQ kredisi, ElevenLabs hakkı; hata varsa nedeni. Ayrıca kısa bir PushNotification gönder.

## Referans: izlenme ve rakip notları (1 Aralık)
- En iyiler: Kar tatili ikilemi 1.382 · Gerilim İkilemi #1 1.360 · Telefon ikilemi 1.111 · Kış özel 960 · Kara Cuma 895 (tutma %74). Son Vagon 138-344. Uzun 100 Zor Seçim 132. 47 abone, haftada ~450 dk.
- Rakipte milyonluk format: tek senaryo + 3-4 numaralı seçenek + "numaranı yaz", seslendirmeli ve esprili anlatım. Uzun: "En Zor 25 Yemek Testi" 150 bin. Kopyalama yok.
- AMA'SI VAR denemeleri: Bedava Ev (sessiz), Benzin Bitti (gerilim, sessiz), Bedava Yemek (sesli, 2 Ara).

# Pıtırcık TV ⭐ — çocuk kanalı (4 Aralık, Hasan onayladı)
Kanal: UCn5D01SPl8XjM2ut4ah9g3w (@pitirciktv-t6k), vidIQ ve Windsor hesap "154531" (gulsunhasan89). Hedef: para kazanma (1.000 abone + 4.000 saat). Dil yok: konuşma/yazı yok, müzik + görüntü; başlık ve açıklama İngilizce + Türkçe, yabancılara açık. Her video ÇOCUKLARA ÖZEL (made_for_kids true).
Program:
- Her gün 3 Shorts (30 sn, dikey): `python3 build_surpriz.py 3 --dikey --seed <tarihten sayı> --tur balon,kutu,balon --out kids_short_<tarih>_N.mp4` (tür sırasını değiştir: balon/kutu/dans/baloncuk). Saatler (İstanbul): 08:30, 16:00, 19:00. Başlık örn. "Pop the Surprise Balloon! 🎈 Which Animal? #shorts #kids".
- HER GÜN 1 uzun video (10:00). Piyasa araştırması (5 Aralık): sürpriz yumurta+renk, oyuncak araba renk, tekerleme derlemeleri, sayma, 1 saat ninni en çok tutanlar. Dönüşüm (gün sırasıyla, tekrar yükleme yok, her seferinde yeni seed ve emoji listesi):
  1) Surprise Eggs: Colors & Animals — `python3 build_surpriz.py 45 --seed S --tur yumurta --melodi twinkle,mary,oldmac --out ...` (ekranda İngilizce renk adı)
  2) Toy Cars Color Surprise — aynı, ANIM listesini taşıtlarla değiştir (🚗🚌🚓🚒🚜🚂✈️🚁🚀⛵), `--tur yumurta,kutu`
  3) Nursery Rhymes melodi derlemesi — `--tur balon,kutu,dans,baloncuk --melodi twinkle,oldmac,row,frere,mary`
  4) Count 1-10 / Balloon Pop Party — `--tur balon,baloncuk,dans --melodi row,frere`
  5) Lullaby 1 Hour Baby Sleep — `python3 build_ninni.py 60 --renk gece|mor|deniz --out ...` (haftada 1-2; döngüsü 60 sn, müzik 1 saat)
  6) Haftada 1: 1 saatlik mega derleme (önceki sahnelerin seg/ dosyalarını birleştir veya 180 sahne render et).
  Melodiler SADECE melodiler.py'deki telifsiz olanlar (twinkle, mary, oldmac, row, frere, brahms). Wheels on the Bus vb. 1929 sonrası şarkı KULLANMA.
  Başlık İKİ DİLLİ (çeviri alanı araçlarla ayarlanamıyor, Hasan elle ekleyemiyor): İngilizce + Türkçe + "| Pıtırcık", ≤100 karakter. Örn "Surprise Eggs 🥚 Sürpriz Yumurtalar | Learn Colors with Animals | Pıtırcık", "Lullaby for Babies 🌙 Bebekler İçin Ninni | 1 Hour | Pıtırcık". Açıklama: önce İngilizce paragraf, sonra Türkçe paragraf; etiketler iki dilli.
- 5 Aralık: Sürpriz Balonlar yüklendi (92QqlDikqLY). İlk ninni (r4hRt66VOOM) YouTube'da işlenemedi; ninni videoları build_ninni.py ile YENİDEN KODLANARAK üretilir (-c copy birleştirme yok).
- 6 Aralık: Surprise Eggs (1Jp2U9_uKrs) + 3 Shorts yüklendi → sıradaki uzun: 2) Toy Cars Color Surprise. Sen Seç uzun videoları build_uzun3.py ile (uzun_kis_061.json örnek; 60 tur, rd 7, bölüm kartları).
- 7 Aralık (6 Ara 17:38 çalışması): Toy Cars Color Surprise (`--tasit` bayrağı eklendi) + 3 araba Shorts planlandı → sıradaki uzun: 3) Nursery Rhymes melodi derlemesi.
- 8 Aralık (7 Ara 17:38 çalışması): Nursery Rhymes melodi derlemesi (seed 1208) + 3 Shorts planlandı → sıradaki uzun: 4) Count 1-10 / Balloon Pop Party.
- 9 Aralık (8 Ara 17:38 çalışması): Balloon Pop Party (seed 1209, kapak Playwright) + 3 Shorts planlandı → sıradaki uzun: 5) Lullaby (build_ninni.py, renk deniz/mor).
- 10 Aralık (9 Ara 17:38 çalışması): Lullaby 1 saat (build_ninni.py --renk deniz --seed 1210, kapak Playwright) + 3 Shorts planlandı → sıradaki uzun: 6) 1 saatlik mega derleme (haftada 1) ya da 1) Surprise Eggs yeni seed.
- 11 Aralık (10 Ara 17:38 çalışması): Surprise Eggs yeni seed (seed 1211, 45 sahne, kapak Playwright) + 3 yumurta Shorts planlandı → sıradaki uzun: 2) Toy Cars (yeni seed) ya da haftalık 6) mega derleme.
- 12 Aralık (11 Ara 17:38 çalışması): Toy Cars yeni seed (seed 1212, --tasit, 45 sahne, kapak Playwright) + 3 araba Shorts planlandı → sıradaki uzun: 3) Nursery Rhymes (yeni seed) ya da haftalık 6) mega derleme.
- 1 Ocak (31 Ara 17:38 çalışması; 12-30 Aralık arası üretim yok): Nursery Rhymes yeni seed (10101, 45 sahne) + 3 Shorts (seed 10102-10104), kapak Playwright → sıradaki uzun: haftalık 6) mega derleme ya da 4) Count 1-10 / Balloon Pop Party (yeni seed).
- 2 Ocak (1 Oca 17:38 çalışması): Balloon Pop Party yeni seed (10201, 45 sahne, kapak Playwright) + 3 Shorts (seed 10202-10204) → sıradaki uzun: 5) Lullaby (yeni renk/seed) ya da haftalık 6) mega derleme.
- ⛔ 15 DAKİKADAN UZUN VİDEO YÜKLEME (2 Ocak'ta fark edildi): kanaldaki 30 dk ve 1 saatlik ninnilerin HİÇBİRİ kanalda yok (r4hRt66VOOM, j1jH7OZL348, _Z5vKf9T1C4, 3hzWfY2YvTU, M4tNAWhijD0); vidIQ "completed" dese de video listede görünmüyor. Büyük olasılıkla kanal telefonla doğrulanmamış. Hasan youtube.com/verify adımını yaptığını söyleyene kadar 5) ninni ve 6) mega derlemeyi ATLA. Yüklemeden sonra videoyu vidiq_user_videos ile mutlaka teyit et.
- 3 Ocak (2 Oca 17:38 çalışması): Surprise Eggs yeni seed (10302, 45 sahne, kapak Playwright) → sıradaki uzun: 2) Toy Cars (yeni seed). Hazır ama yüklenmemiş 1 saatlik ninni: kids/out/kids_uzun_0103_ninni_mor.mp4 + pitircik_thumb_ninni_0103.jpg (kanal doğrulanınca kullan).
- 1 Ocak notu: Hasan kendi videolarını (oyun, Gece Kuryesi) de planlıyor; 20:00 doluysa Video 1 gerilim 21:00'e (uzun video günü 20:40) konur.
- 31 Aralık notları: Windsor ücretsiz planda okuma kapalı (2 hesap bağlı), ama `youtube_reply_to_comment` YAZMA çalışıyor; yorumları vidIQ `vidiq_video_comments` ile oku. build_ikilem2/build_secim4 artık `"devami"` alanını destekliyor. Son uzun videolar: K_dieC7fwpQ (50 Gerilim), rzQKdAqf7VE (60 Kış).
- Shorts: o günün uzun videosundan aynı sahne türüyle `--dikey` 30 sn, açıklamada "Full video on our channel ⭐".
- Ayda 1 tane 1 saatlik derleme ("Pıtırcık Mega Compilation 1 Hour").
Çalışma: `cd kids`, render 15 dk video ~10 dk sürer (nohup + bekle). Barındırma: kids/out/, push video-assets (100 MB altı).
Yükleme: önce Windsor `upload_video` (account 154531, made_for_kids true, public, category_id "1", publish_at). Windsor günlük kapasitesi doluysa vidIQ draft (5 Aralık: Hasan kanalın varsayılan kitlesini "çocuklara özel" yaptığını teyit etti, vidIQ'dan yükleme SERBEST) (platformAccountId UCn5D01SPl8XjM2ut4ah9g3w, privacyStatus public, categoryId 1, thumbnailImageId). Shorts'lar ve uzunlar vidIQ'dan yüklenebilir (Windsor kotasını yorum/analize sakla).
Kapak: Canva (kota varsa) yoksa Playwright ile (kids/pit.js karakteri): renkli, Pıtırcık + hayvanlar, tek kelime İngilizce ("SURPRISE!", "WOW!"). Uzunlarda kapak şart.
Oynatma listeleri: "Surprise Balloons", "Pıtırcık Shorts" — yoksa Hasan'a açmasını söyle, varsa add_video_to_playlist.
Raporda Pıtırcık için tek satır ekle (yüklenen + abone + izlenme saati).
