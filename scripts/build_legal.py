#!/usr/bin/env python3
"""Yasal sayfaları (Mesafeli Satış, Ön Bilgilendirme, İptal-İade, KVKK) üretir.

Satıcı bilgilerini aşağıdaki SELLER sözlüğünde güncelleyip çalıştırın:
    python3 scripts/build_legal.py
Çıktı: yasal/*.html  (TR + EN, aynı sayfada)
Boş bırakılan alanlar sayfada sarı "doldurulacak" işaretiyle görünür.
"""
from pathlib import Path
import html

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "yasal"

SELLER = {
    "name": "Burkan Çilingir",  # Satıcının adı soyadı (şahıs şirketi sahibi)
    "trade": "Shape Training Club",
    "tax_office": "Kaş Vergi Dairesi",
    "tax_no": "",          # Bilerek boş: TCKN olduğu için sitede gösterilmez (yasal zorunluluk değil)
    "address": "Yasemen Sokak No:17, Kalkan, 07960 Kaş/Antalya, Türkiye",
    "phone": "+90 530 378 57 08",
    "kids_phone": "+90 534 735 13 33",
    "email": "shapetrainingclub@gmail.com",
    "web": "https://shapetrainingclub.net",
    "updated": "9 Aralık 2026",
    "updated_en": "9 December 2026",
}


def f(key):
    v = SELLER.get(key, "")
    return html.escape(v) if v else '<mark class="todo">[doldurulacak / to be filled]</mark>'


def seller_block(lang):
    if lang == "tr":
        return f"""<dl class="seller">
<dt>Satıcı (Hizmet Sağlayıcı)</dt><dd>{f('name')} – {f('trade')} (şahıs işletmesi)</dd>
<dt>Adres</dt><dd>{f('address')}</dd>
<dt>Vergi dairesi</dt><dd>{f('tax_office')} <small>(vergi kimlik numarası ödeme onayında ve faturada yer alır)</small></dd>
<dt>Telefon</dt><dd>{f('phone')} (SHAPE KIDS: {f('kids_phone')})</dd>
<dt>E-posta</dt><dd>{f('email')}</dd>
<dt>Web sitesi</dt><dd>{f('web')}</dd></dl>"""
    return f"""<dl class="seller">
<dt>Seller (Service Provider)</dt><dd>{f('name')} – {f('trade')} (sole proprietorship)</dd>
<dt>Address</dt><dd>{f('address')}</dd>
<dt>Tax office</dt><dd>{f('tax_office')} <small>(tax ID number is shown on the payment confirmation and invoice)</small></dd>
<dt>Phone</dt><dd>{f('phone')} (SHAPE KIDS: {f('kids_phone')})</dd>
<dt>Email</dt><dd>{f('email')}</dd>
<dt>Website</dt><dd>{f('web')}</dd></dl>"""


SERVICES_TR = """<ul>
<li>Spor salonu kullanım üyelikleri (1 gün, 1 hafta, 10 gün, 2 hafta, 1 ay, 3 ay, 6 ay, 12 ay),</li>
<li>Grup dersleri (HYROX, HIIT, kuvvet ve kondisyon) katılım hakları,</li>
<li>SHAPE KIDS çocuk grup dersi paketleri,</li>
<li>Kişisel antrenörlük (Personal Coaching) ve online koçluk paketleri.</li></ul>"""
SERVICES_EN = """<ul>
<li>Gym access memberships (1 day, 1 week, 10 days, 2 weeks, 1 month, 3, 6 and 12 months),</li>
<li>Group class entries (HYROX, HIIT, strength &amp; conditioning),</li>
<li>SHAPE KIDS children's group class packages,</li>
<li>Personal coaching and online coaching packages.</li></ul>"""

DOCS = {}

DOCS["mesafeli-satis-sozlesmesi"] = dict(
    title_tr="Mesafeli Satış Sözleşmesi", title_en="Distance Sales Agreement",
    tr=lambda: f"""
<h2>1. Taraflar</h2>
<p>İşbu sözleşme, aşağıda bilgileri yer alan Satıcı ile {f('web')} internet sitesi üzerinden hizmet satın alan Alıcı (Tüketici) arasında, 6502 sayılı Tüketicinin Korunması Hakkında Kanun ve Mesafeli Sözleşmeler Yönetmeliği hükümlerine uygun olarak elektronik ortamda kurulmuştur.</p>
{seller_block('tr')}
<p><strong>Alıcı:</strong> Ödeme sırasında adı soyadı, telefonu ve e-posta adresi alınan kişidir. Çocuklara yönelik SHAPE KIDS hizmetlerinde Alıcı, çocuğun velisi veya yasal temsilcisidir.</p>

<h2>2. Sözleşmenin konusu</h2>
<p>Sözleşmenin konusu, Alıcı'nın internet sitesi üzerinden satın aldığı aşağıdaki hizmetlerin sunulmasına ilişkin tarafların hak ve yükümlülükleridir:</p>
{SERVICES_TR}
<p>Hizmetin türü, süresi ve satış fiyatı ödeme sayfasında ve Alıcı'ya gönderilen ödeme onayında yer alır.</p>

<h2>3. Fiyat ve ödeme</h2>
<ul>
<li>Fiyatlar Türk Lirası (TL) cinsindendir ve KDV dahildir. Online ödemelerde sitedeki <strong>kart fiyatı</strong> uygulanır.</li>
<li>Ödeme, lisanslı ödeme kuruluşu <strong>iyzico</strong> altyapısı üzerinden kredi kartı veya banka kartı ile yapılır. Kart bilgileri Satıcı tarafından görülmez ve saklanmaz.</li>
<li>Sitede yabancı para birimlerinde gösterilen tutarlar bilgi amaçlıdır; tahsilat TL olarak yapılır. Kart sahibinin bankası farklı para birimine çevirme yaparsa kur farkı ve masraflar Alıcı'ya aittir.</li></ul>

<h2>4. Hizmetin ifası (teslimi)</h2>
<ul>
<li>Satın alınan hizmet fiziksel teslimat gerektirmez; Satıcı'nın yukarıdaki adresindeki tesiste sunulur. Online koçluk hizmeti uzaktan sunulur.</li>
<li><strong>Üyelik ve paket süresi, Alıcı'nın tesise ilk giriş yaptığı gün başlar</strong> ve satın alınan süre boyunca geçerlidir. Online koçlukta süre, programın Alıcı'ya ilk iletildiği gün başlar.</li>
<li>Alıcı, ilk girişte kimliğini ve ödeme onayını (e-posta/SMS) göstermekle yükümlüdür.</li>
<li>SHAPE KIDS grup dersleri cumartesi günleri yapılır; ders saatleri Satıcı tarafından WhatsApp üzerinden bildirilir. Kontenjan sınırlıdır.</li></ul>

<h2>5. Cayma hakkı</h2>
<p>Alıcı, sözleşmenin kurulduğu (ödemenin yapıldığı) günden itibaren <strong>14 gün</strong> içinde, gerekçe göstermeksizin cayma hakkına sahiptir; <strong>ancak hizmetin ifasına başlanmamış olması şarttır.</strong></p>
<p>Mesafeli Sözleşmeler Yönetmeliği'nin 15. maddesinin (ğ) bendi uyarınca, cayma hakkı süresi sona ermeden önce <strong>Tüketici'nin onayı ile ifasına başlanan hizmetlerde cayma hakkı kullanılamaz.</strong> Alıcı, ödemeyi tamamlayarak, tesise ilk girişini yaptığı anda hizmetin kendi onayıyla başladığını ve <strong>bu andan itibaren cayma hakkını kaybedeceğini</strong> kabul eder.</p>
<p>Cayma bildirimi, süresi içinde {f('email')} adresine e-posta ile veya {f('phone')} numarasına yazılı mesajla yapılır. Ayrıntılar <a href="iptal-iade.html">İptal ve İade Koşulları</a> sayfasındadır.</p>

<h2>6. Tarafların yükümlülükleri</h2>
<ul>
<li>Satıcı, hizmeti tesis kuralları çerçevesinde, ilan edilen çalışma saatleri içinde sunar. Resmî tatil, bakım ve zorunlu durumlarda çalışma saatleri değişebilir; bu değişiklikler sitede ve tesiste duyurulur.</li>
<li>Alıcı, tesis kurallarına, güvenlik ve hijyen kurallarına ve antrenörlerin talimatlarına uymakla yükümlüdür.</li>
<li>Alıcı, spor yapmasına engel bir sağlık durumu olmadığını beyan eder; varsa önceden Satıcı'ya bildirir ve gerekiyorsa hekim onayı alır.</li>
<li>Üyelik kişiye özeldir; başkasına devredilemez, kullandırılamaz.</li>
<li>Satıcı, hizmeti kendi kusuru veya zorunlu bir sebeple (ör. tesisin kapanması) sunamazsa, kullanılamayan sürenin bedelini Alıcı'ya iade eder.</li></ul>

<h2>7. Kişisel veriler</h2>
<p>Alıcı'nın kişisel verileri <a href="kvkk-aydinlatma.html">KVKK Aydınlatma Metni</a>'nde açıklandığı şekilde işlenir.</p>

<h2>8. Uyuşmazlıkların çözümü</h2>
<p>Bu sözleşmeden doğan uyuşmazlıklarda, Ticaret Bakanlığı'nca her yıl ilan edilen parasal sınırlar dâhilinde Alıcı'nın yerleşim yerindeki veya hizmeti satın aldığı yerdeki <strong>Tüketici Hakem Heyetleri</strong>, bu sınırları aşan durumlarda <strong>Tüketici Mahkemeleri</strong> yetkilidir. Başvurular e-Devlet üzerinden TÜBİS ile de yapılabilir.</p>

<h2>9. Yürürlük</h2>
<p>Alıcı, ödeme sayfasında bu sözleşmeyi ve <a href="on-bilgilendirme-formu.html">Ön Bilgilendirme Formu</a>'nu okuduğunu onaylayıp ödemeyi tamamladığı anda sözleşme kurulmuş olur. Sözleşmenin bir kopyası Alıcı'nın e-posta adresine gönderilir ve bu sayfada saklanır.</p>
""",
    en=lambda: f"""
<p class="note">This English text is provided for information. In case of any difference, the Turkish version prevails.</p>
<h2>1. Parties</h2>
<p>This agreement is concluded electronically between the Seller below and the Buyer (Consumer) who purchases a service on {f('web')}, in accordance with Turkish Consumer Protection Law No. 6502 and the Distance Contracts Regulation.</p>
{seller_block('en')}
<p><strong>Buyer:</strong> the person whose name, phone number and email are collected at checkout. For SHAPE KIDS services, the Buyer is the child's parent or legal guardian.</p>
<h2>2. Subject</h2>
<p>The rights and obligations of the parties regarding the following services purchased on the website:</p>
{SERVICES_EN}
<p>The type, duration and price of the service are shown on the payment page and in the payment confirmation sent to the Buyer.</p>
<h2>3. Price and payment</h2>
<ul><li>Prices are in Turkish lira (TRY) and include VAT. The website's <strong>card price</strong> applies to online payments.</li>
<li>Payment is made by credit or debit card through the licensed payment institution <strong>iyzico</strong>. Card details are never seen or stored by the Seller.</li>
<li>Amounts shown in other currencies are for information; the charge is made in TRY. Any conversion fees charged by the card issuer are borne by the Buyer.</li></ul>
<h2>4. Performance of the service</h2>
<ul><li>No physical delivery is involved; the service is provided at the Seller's facility at the address above. Online coaching is provided remotely.</li>
<li><strong>The membership or package period starts on the day of the Buyer's first visit to the gym</strong> and runs for the purchased period. For online coaching it starts on the day the first programme is sent.</li>
<li>On the first visit the Buyer shows an ID and the payment confirmation (email/SMS).</li>
<li>SHAPE KIDS group classes take place on Saturdays; class times are confirmed via WhatsApp. Places are limited.</li></ul>
<h2>5. Right of withdrawal</h2>
<p>The Buyer may withdraw from the agreement without giving a reason within <strong>14 days</strong> of the purchase, <strong>provided the service has not started.</strong></p>
<p>Under Article 15(ğ) of the Distance Contracts Regulation, the right of withdrawal does not apply to services whose performance has begun, <strong>with the consumer's approval</strong>, before the withdrawal period ends. By completing payment, the Buyer accepts that the service starts with their approval at their first visit to the gym and that <strong>the right of withdrawal ends at that moment.</strong></p>
<p>Withdrawal notices are sent within the period to {f('email')} or as a written message to {f('phone')}. See the <a href="iptal-iade.html">Cancellation and Refund Policy</a>.</p>
<h2>6. Obligations</h2>
<ul><li>The Seller provides the service within published opening hours and gym rules. Hours may change on public holidays, for maintenance or in force majeure; changes are announced on the website and at the gym.</li>
<li>The Buyer follows gym, safety and hygiene rules and the instructions of the coaches.</li>
<li>The Buyer declares having no health condition that prevents exercise, or informs the Seller in advance and obtains medical clearance where necessary.</li>
<li>Memberships are personal and cannot be transferred or shared.</li>
<li>If the Seller cannot provide the service through its own fault or force majeure (e.g. the gym closes), it refunds the unused part.</li></ul>
<h2>7. Personal data</h2><p>Personal data is processed as described in the <a href="kvkk-aydinlatma.html">Privacy Notice</a>.</p>
<h2>8. Disputes</h2><p>Consumer Arbitration Committees (within the monetary limits announced each year by the Ministry of Trade) and Consumer Courts of Türkiye are competent.</p>
<h2>9. Effect</h2><p>The agreement is concluded when the Buyer confirms on the payment page that they have read this agreement and the <a href="on-bilgilendirme-formu.html">Pre-Information Form</a> and completes payment. A copy is sent to the Buyer by email.</p>
""")

DOCS["on-bilgilendirme-formu"] = dict(
    title_tr="Ön Bilgilendirme Formu", title_en="Pre-Information Form",
    tr=lambda: f"""
<p>Bu form, Mesafeli Sözleşmeler Yönetmeliği'nin 5. maddesi uyarınca, sözleşme kurulmadan önce Alıcı'yı bilgilendirmek amacıyla hazırlanmıştır.</p>
<h2>1. Satıcı bilgileri</h2>
{seller_block('tr')}
<h2>2. Hizmetin temel nitelikleri</h2>
{SERVICES_TR}
<p>Seçilen hizmetin adı, süresi ve kapsamı ödeme sayfasında gösterilir. Hizmet, Satıcı'nın Kalkan'daki tesisinde (online koçlukta uzaktan) sunulur.</p>
<h2>3. Toplam fiyat</h2>
<p>Hizmetin vergiler dahil toplam fiyatı ödeme sayfasında TL olarak gösterilir. Ek bir teslimat veya kargo ücreti yoktur.</p>
<h2>4. Ödeme</h2>
<p>Ödeme, iyzico güvenli ödeme altyapısı üzerinden kredi kartı veya banka kartı ile peşin yapılır.</p>
<h2>5. Hizmetin başlangıcı ve süresi</h2>
<p>Üyelik ve paket süresi <strong>Alıcı'nın tesise ilk giriş yaptığı gün</strong> başlar ve satın alınan süre kadar devam eder.</p>
<h2>6. Cayma hakkı</h2>
<p>Alıcı, ödeme tarihinden itibaren 14 gün içinde, <strong>hizmet başlamamışsa</strong> cayma hakkını kullanabilir. Tesise ilk giriş yapıldığında hizmet Alıcı'nın onayıyla başlamış sayılır ve Yönetmelik'in 15/1-ğ maddesi uyarınca <strong>cayma hakkı sona erer; bu andan sonra iade yapılmaz.</strong> Cayma bildirimi {f('email')} adresine veya {f('phone')} numarasına yazılı olarak yapılır. İade, bildirimden itibaren en geç 14 gün içinde ödemenin yapıldığı karta yapılır.</p>
<h2>7. Şikâyet ve başvuru</h2>
<p>Şikâyetler için Satıcı'ya yukarıdaki iletişim bilgilerinden ulaşılabilir. Alıcı, uyuşmazlıklarda Tüketici Hakem Heyetleri'ne ve Tüketici Mahkemeleri'ne başvurabilir.</p>
""",
    en=lambda: f"""
<p class="note">English translation for information. The Turkish version prevails.</p>
<p>This form informs the Buyer before the contract is concluded, under Article 5 of the Distance Contracts Regulation.</p>
<h2>1. Seller</h2>{seller_block('en')}
<h2>2. Main characteristics of the service</h2>{SERVICES_EN}
<p>The selected service's name, duration and scope are shown on the payment page. It is provided at the Seller's gym in Kalkan (online coaching remotely).</p>
<h2>3. Total price</h2><p>The total price including taxes is shown in TRY on the payment page. There are no delivery charges.</p>
<h2>4. Payment</h2><p>Payment is made in full by credit or debit card through iyzico's secure payment system.</p>
<h2>5. Start and duration</h2><p>The membership or package starts <strong>on the day of the Buyer's first visit to the gym</strong> and lasts for the purchased period.</p>
<h2>6. Right of withdrawal</h2><p>Within 14 days of payment the Buyer may withdraw <strong>if the service has not started</strong>. The first visit to the gym starts the service with the Buyer's approval; under Article 15(1)(ğ) of the Regulation <strong>the right of withdrawal then ends and no refund is made.</strong> Notices go to {f('email')} or {f('phone')} in writing. Refunds are made to the card used within 14 days of the notice.</p>
<h2>7. Complaints</h2><p>Contact the Seller using the details above. Consumers may also apply to Consumer Arbitration Committees and Consumer Courts.</p>
""")

DOCS["iptal-iade"] = dict(
    title_tr="İptal, Cayma ve İade Koşulları", title_en="Cancellation and Refund Policy",
    tr=lambda: f"""
<div class="summary"><strong>Kısaca:</strong> Ödemeden sonra salona hiç gelmeden 14 gün içinde vazgeçerseniz paranızın tamamı iade edilir. <strong>Salona ilk girişinizi yaptıktan sonra, ya da 14 gün geçtikten sonra iade yapılmaz.</strong></div>
<h2>1. Hizmet başlamadan önce cayma (14 gün)</h2>
<p>Ödeme tarihinden itibaren 14 gün içinde ve tesise ilk girişinizi yapmadan önce, gerekçe göstermeden cayabilirsiniz. Bunun için {f('email')} adresine e-posta gönderin veya {f('phone')} numarasına WhatsApp/SMS ile yazın. Mesajınızda adınızı, ödeme tarihini ve satın aldığınız hizmeti belirtin.</p>
<h2>2. Hizmet başladıktan sonra</h2>
<p>Üyelik ve paketler, tesise ilk girişinizle sizin onayınızla başlar. Mesafeli Sözleşmeler Yönetmeliği'nin 15/1-ğ maddesi uyarınca, hizmet başladıktan sonra cayma hakkı kullanılamaz ve <strong>ücret iadesi yapılmaz.</strong> Kullanılmayan günler, dersler veya seanslar için de iade yapılmaz.</p>
<h2>3. 14 gün geçtikten sonra</h2>
<p>14 günlük süre dolduktan sonra, hizmet hiç kullanılmamış olsa bile iade yapılmaz. Satın alınan üyelik, ilk girişle başlatılıp kullanılabilir.</p>
<h2>4. Satıcı kaynaklı iptal</h2>
<p>Tesisin kapanması gibi Satıcı'dan kaynaklanan veya zorunlu bir sebeple hizmet sunulamazsa, kullanılamayan sürenin ya da derslerin bedeli iade edilir veya Alıcı'nın onayıyla süre uzatılır.</p>
<h2>5. İadenin yapılışı</h2>
<p>Haklı bir iade talebi, bildirimin bize ulaştığı tarihten itibaren <strong>en geç 14 gün</strong> içinde, ödemenin yapıldığı karta iyzico üzerinden yapılır. Tutarın hesabınıza yansıma süresi bankanıza bağlıdır.</p>
<h2>6. Devir</h2>
<p>Üyelikler kişiye özeldir; başka bir kişiye devredilemez.</p>
""",
    en=lambda: f"""
<p class="note">English translation for information. The Turkish version prevails.</p>
<div class="summary"><strong>In short:</strong> if you change your mind within 14 days of payment and have not visited the gym yet, you get a full refund. <strong>After your first visit, or after 14 days, no refunds are made.</strong></div>
<h2>1. Before the service starts (14 days)</h2><p>Within 14 days of payment and before your first visit, you may withdraw without a reason. Email {f('email')} or send a WhatsApp/SMS to {f('phone')} with your name, payment date and the service purchased.</p>
<h2>2. After the service starts</h2><p>Memberships and packages start with your approval at your first visit. Under Article 15(1)(ğ) of the Distance Contracts Regulation, the right of withdrawal then ends and <strong>no refund is made</strong>, including for unused days, classes or sessions.</p>
<h2>3. After 14 days</h2><p>After the 14-day period no refund is made, even if the service has not been used. The membership can still be started with your first visit.</p>
<h2>4. Cancellation by the Seller</h2><p>If the service cannot be provided because of the Seller or force majeure (e.g. the gym closes), the unused part is refunded or, with your agreement, the period is extended.</p>
<h2>5. How refunds are made</h2><p>Valid refunds are made <strong>within 14 days</strong> of receiving your notice, to the card used for payment, via iyzico. When it appears on your account depends on your bank.</p>
<h2>6. Transfer</h2><p>Memberships are personal and cannot be transferred.</p>
""")

DOCS["kvkk-aydinlatma"] = dict(
    title_tr="KVKK Aydınlatma Metni – Online Satış", title_en="Privacy Notice – Online Sales",
    tr=lambda: f"""
<p>6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) uyarınca, {f('web')} üzerinden hizmet satın alan kişilerin verilerinin nasıl işlendiğini açıklarız. SHAPE Coaching mobil uygulamasının aydınlatma metni için <a href="../gizlilik.html">buraya</a> bakınız.</p>
<h2>1. Veri sorumlusu</h2>{seller_block('tr')}
<h2>2. İşlenen veriler</h2>
<ul><li>Kimlik ve iletişim: ad soyad, telefon, e-posta; SHAPE KIDS'te çocuğun adı ve yaşı,</li>
<li>İşlem: satın alınan hizmet, tutar, ödeme tarihi, ödeme onay numarası,</li>
<li>Kart bilgileri: <strong>Satıcı tarafından işlenmez ve saklanmaz</strong>; doğrudan iyzico tarafından işlenir.</li></ul>
<h2>3. Amaçlar ve hukuki sebepler</h2>
<p>Veriler; sözleşmenin kurulması ve ifası (KVKK m.5/2-c), ödeme ve muhasebe kayıtlarının tutulması gibi hukuki yükümlülükler (m.5/2-ç) ve hizmetle ilgili bilgilendirme yapılması amacıyla işlenir.</p>
<h2>4. Aktarım</h2>
<p>Veriler yalnızca ödeme için <strong>iyzico Ödeme Hizmetleri A.Ş.</strong>'ye, kayıtların saklandığı altyapı sağlayıcısı Supabase'e (sunucular AB/Frankfurt) ve yasal zorunluluk hâlinde yetkili kamu kurumlarına aktarılır.</p>
<h2>5. Saklama süresi</h2>
<p>Ödeme ve fatura kayıtları vergi mevzuatının öngördüğü süre (10 yıl) boyunca, diğer veriler hizmet ilişkisi süresince saklanır.</p>
<h2>6. Haklarınız</h2>
<p>KVKK'nın 11. maddesi kapsamındaki haklarınız (bilgi talep etme, düzeltme, silme, itiraz vb.) için {f('email')} adresine başvurabilirsiniz.</p>
""",
    en=lambda: f"""
<p class="note">English translation for information. The Turkish version prevails.</p>
<p>Under Turkish Personal Data Protection Law No. 6698 (KVKK), we explain how we process the data of people who buy services on {f('web')}. For the SHAPE Coaching app, see <a href="../gizlilik.html#privacy-en">its privacy notice</a>.</p>
<h2>1. Data controller</h2>{seller_block('en')}
<h2>2. Data processed</h2><ul><li>Identity and contact: name, phone, email; for SHAPE KIDS the child's name and age,</li><li>Transaction: service purchased, amount, payment date, payment reference,</li><li>Card details: <strong>never processed or stored by the Seller</strong>; handled directly by iyzico.</li></ul>
<h2>3. Purposes and legal bases</h2><p>To conclude and perform the contract (KVKK Art. 5/2-c), to keep payment and accounting records as required by law (Art. 5/2-ç), and to send service information.</p>
<h2>4. Transfers</h2><p>Only to <strong>iyzico Ödeme Hizmetleri A.Ş.</strong> for payment, to our hosting provider Supabase (servers in Frankfurt, EU), and to authorities where required by law.</p>
<h2>5. Retention</h2><p>Payment and invoice records for the period required by tax law (10 years); other data for the duration of the service relationship.</p>
<h2>6. Your rights</h2><p>To exercise your rights under Article 11 of KVKK, email {f('email')}.</p>
""")

CSS = """:root{--ink:#05090f;--panel:#0b1623;--line:rgba(178,210,239,.16);--text:#d9e4ee;--muted:#93a8bd;--blue:#2489ff;--light:#65b4ff}
*{box-sizing:border-box}html{background:var(--ink)}body{margin:0;background:radial-gradient(900px 500px at 85% -10%,rgba(36,137,255,.14),transparent 70%),var(--ink);color:var(--text);font:16px/1.7 Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--light)}header{border-bottom:1px solid var(--line);background:rgba(3,8,14,.85);position:sticky;top:0;backdrop-filter:blur(14px);z-index:2}
.bar{max-width:860px;margin:auto;padding:14px 20px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.brand{color:#fff;text-decoration:none;font-weight:900;letter-spacing:.14em;font-size:18px}.brand i{font-style:normal;color:var(--blue)}.brand small{margin-left:10px;color:var(--muted);font-size:10px;letter-spacing:.22em;font-weight:800}
.langs{display:flex;gap:4px;padding:4px;border:1px solid var(--line);border-radius:12px}.langs button{border:0;border-radius:8px;padding:6px 12px;background:transparent;color:var(--muted);font:800 12px Inter,sans-serif;cursor:pointer}.langs button[aria-pressed=true]{background:var(--blue);color:#fff}
main{max-width:860px;margin:auto;padding:36px 20px 70px}h1{margin:0 0 6px;font-size:clamp(28px,5vw,40px);line-height:1.1;letter-spacing:-.03em;color:#fff}
.updated{color:var(--muted);font-size:13px;margin:0 0 26px}h2{margin:34px 0 8px;font-size:19px;color:#fff}p,li{color:var(--text)}ul{padding-left:20px}
.seller{display:grid;grid-template-columns:max-content 1fr;gap:8px 18px;margin:14px 0;padding:18px 20px;border:1px solid var(--line);border-radius:16px;background:var(--panel)}.seller dt{color:var(--muted);font-size:13px;font-weight:700}.seller dd{margin:0}
.summary{padding:16px 20px;border-radius:16px;border:1px solid rgba(255,210,94,.45);background:rgba(255,210,94,.08)}
.note{color:var(--muted);font-size:13px;font-style:italic}mark.todo{background:#ffd25e;color:#202d53;padding:1px 6px;border-radius:6px;font-weight:700}
nav.docs{display:flex;flex-wrap:wrap;gap:8px;margin:40px 0 0;padding-top:24px;border-top:1px solid var(--line)}nav.docs a{padding:8px 14px;border:1px solid var(--line);border-radius:999px;text-decoration:none;font-size:13px;font-weight:700}
[data-lang-block]{display:none}html[lang=tr] [data-lang-block=tr],html[lang=en] [data-lang-block=en]{display:block}
@media(max-width:600px){.seller{grid-template-columns:1fr;gap:2px}.seller dd{margin-bottom:8px}.brand small{display:none}}
@media print{header,nav.docs{display:none}body{background:#fff;color:#000}p,li,h1,h2{color:#000}}
"""

PAGE = """<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title_tr} | Shape Training Club Kalkan</title>
<meta name="description" content="{title_tr} – Shape Training Club, Kalkan. {title_en}.">
<link rel="canonical" href="https://shapetrainingclub.net/yasal/{slug}.html">
<link rel="icon" href="../shape-icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="legal.css?v=1">
<script>try{{var l=(new URLSearchParams(location.search).get("lang")||localStorage.getItem("shape-language")||"tr").slice(0,2);document.documentElement.lang=(l==="tr")?"tr":"en"}}catch(e){{}}</script>
</head><body>
<header><div class="bar"><a class="brand" href="../">SH<i>A</i>PE<small>TRAINING CLUB · KALKAN</small></a>
<div class="langs" role="group" aria-label="Language"><button type="button" data-set="tr">TR</button><button type="button" data-set="en">EN</button></div></div></header>
<main>
<section data-lang-block="tr" lang="tr"><h1>{title_tr}</h1><p class="updated">Son güncelleme: {updated}</p>{body_tr}</section>
<section data-lang-block="en" lang="en"><h1>{title_en}</h1><p class="updated">Last updated: {updated_en}</p>{body_en}</section>
<nav class="docs" aria-label="Legal">{links}</nav>
</main>
<script>(function(){{function p(){{document.querySelectorAll("[data-set]").forEach(function(b){{b.setAttribute("aria-pressed",String(b.dataset.set===document.documentElement.lang))}})}}document.querySelectorAll("[data-set]").forEach(function(b){{b.addEventListener("click",function(){{document.documentElement.lang=b.dataset.set;p()}})}});p()}})();</script>
</body></html>
"""


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "legal.css").write_text(CSS)
    links = "".join(f'<a href="{s}.html">{d["title_tr"]} · {d["title_en"]}</a>' for s, d in DOCS.items())
    for slug, d in DOCS.items():
        page = PAGE.format(slug=slug, title_tr=d["title_tr"], title_en=d["title_en"], body_tr=d["tr"](), body_en=d["en"](),
                           updated=SELLER["updated"], updated_en=SELLER["updated_en"], links=links)
        (OUT / f"{slug}.html").write_text(page)
    missing = [k for k in ("name", "tax_office") if not SELLER[k]]
    print("ok:", ", ".join(DOCS), "| eksik:", missing or "yok")


if __name__ == "__main__":
    main()
