# -*- coding: utf-8 -*-
"""Local AI assistant page: on-site industrial appliance for mills and consultants."""
from build3 import L


def ai(lang):
    asset = "../" if lang != "en" else ""
    return f"""
<section class="page-head">
  <div class="wrap">
    <p class="eyebrow">{L(lang,'KSTS Local AI Assistant · on-site appliance','Pembantu AI Tempatan KSTS · perkakas di tapak','KSTS 本地 AI 助理 · 厂内整机')}</p>
    <h1>{L(lang,
      'An assistant that lives in the mill — not in someone else’s cloud.',
      'Pembantu yang tinggal di kilang — bukan di awan orang lain.',
      '一个住在厂里的助理，而不是住在别人云端的助理。')}</h1>
    <p class="lead">{L(lang,
      'Built for palm oil mill owners, estate managers, consulting engineers and plant teams in Malaysia and Indonesia. A compact industrial appliance sits in your office, answers on WhatsApp or WeChat, reads your documents, drawings and voice notes, and drafts the report in English, Bahasa Malaysia or Chinese.',
      'Dibina untuk pemilik kilang kelapa sawit, pengurus estet, jurutera perunding dan pasukan loji di Malaysia dan Indonesia. Satu perkakas industri padat duduk di pejabat anda, menjawab di WhatsApp atau WeChat, membaca dokumen, lukisan dan nota suara anda, serta merangka laporan dalam bahasa Inggeris, Bahasa Malaysia atau Cina.',
      '为马来西亚、印尼的棕油厂老板、园丘经理、咨询工程师与工厂团队而做。一台紧凑的工业整机放在办公室，用 WhatsApp 或微信对话，能读文档、图纸和语音，用英文、马来文或中文起草报告。')}</p>
  </div>
</section>

<section class="tight">
  <div class="wrap">
    <figure style="margin:0 0 30px">
      <img src="{asset}assets/img/ai/ai-appliance.jpg" alt="Industrial AI appliance for palm oil mills and consultants" loading="lazy" style="width:100%;display:block;border:1px solid var(--line);border-radius:var(--radius);background:#fff">
      <figcaption class="small" style="margin-top:12px">{L(lang,
        'Industrial appliance. Illustration; enclosure and port layout vary by order.',
        'Perkakas industri. Ilustrasi; selongsong dan susun atur port berbeza mengikut pesanan.',
        '工业整机。示意图；外壳与接口布局随订单配置而变。')}</figcaption>
    </figure>
    <div class="stats" style="margin-top:0">
      <div class="stat"><b>{L(lang,'On-site','Di tapak','在厂里')}</b><span>{L(lang,'Runs in the mill office, not in a public cloud account','Berjalan di pejabat kilang, bukan dalam akaun awan awam','跑在厂里办公室，不在公共云账号里')}</span></div>
      <div class="stat"><b>3 languages</b><span>{L(lang,'English · Bahasa Malaysia · 中文','Inggeris · Bahasa Malaysia · 中文','英文 · 马来文 · 中文')}</span></div>
      <div class="stat"><b>{L(lang,'One entry','Satu pintu','一个入口')}</b><span>{L(lang,'WhatsApp or WeChat — no new app to install','WhatsApp atau WeChat — tiada aplikasi baharu','WhatsApp 或微信——不用装新 App')}</span></div>
      <div class="stat"><b>Word · PDF · Excel</b><span>{L(lang,'Deliverables you can send or file','Hasil kerja yang boleh dihantar atau difail','能直接发或归档的交付物')}</span></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{L(lang,'Who it is for','Untuk siapa','给谁用')}</p>
      <h2>{L(lang,'Three people in the same mill, three different jobs','Tiga orang dalam kilang yang sama, tiga kerja berbeza','同一个厂里的三种人，三种用法')}</h2>
      <p class="lead">{L(lang,
        'The assistant is not a generic chatbot. It is configured around one role, one set of documents and one way of working — then it stays with the job.',
        'Pembantu ini bukan chatbot generik. Ia dikonfigurasi untuk satu peranan, satu set dokumen dan satu cara kerja — kemudian ia kekal dengan kerja itu.',
        '它不是通用聊天机器人。它围绕一个角色、一套文档、一种工作方式预置，然后长期跟着这份工作走。')}</p>
    </div>
    <div class="grid-3">
      <article class="card">
        <p class="tag">{L(lang,'01 · Owners &amp; CEOs','01 · Pemilik &amp; CEO','01 · 老板与 CEO')}</p>
        <h3>{L(lang,'The morning position, in one message','Kedudukan pagi, dalam satu mesej','一条消息，看到今早全貌')}</h3>
        <p>{L(lang,
          'Ask for production, downtime, CPO price, outstanding approvals and the decisions waiting for you. Get a one-page answer, not a dashboard you have to log into.',
          'Minta pengeluaran, masa henti, harga CPO, kelulusan tertunggak dan keputusan yang menunggu. Dapat jawapan satu halaman, bukan papan pemuka yang perlu log masuk.',
          '问产量、停机、CPO 价格、待批事项和等你拍板的事。回的是一页结论，不是一个还要登录的看板。')}</p>
      </article>
      <article class="card">
        <p class="tag">{L(lang,'02 · Consultants','02 · Perunding','02 · 咨询公司')}</p>
        <h3>{L(lang,'One dossier per client, one method across mills','Satu dosier setiap klien, satu kaedah merentas kilang','每个客户一份档案，一套方法复用到各厂')}</h3>
        <p>{L(lang,
          'Turn a site visit into a draft report before you leave the estate. Reuse the same method, templates and evidence chain at the next mill without rebuilding it from scratch.',
          'Tukar lawatan tapak menjadi draf laporan sebelum anda meninggalkan estet. Guna semula kaedah, templat dan rantaian bukti yang sama di kilang seterusnya tanpa membina semula.',
          '现场看完，还没出园丘报告初稿就出来了。同一套方法、模板与证据链，到下一个厂直接复用，不用从头再搭。')}</p>
      </article>
      <article class="card">
        <p class="tag">{L(lang,'03 · Plant engineers','03 · Jurutera loji','03 · 工厂工程师')}</p>
        <h3>{L(lang,'The manual, the drawing, the last repair','Manual, lukisan, pembaikan terakhir','手册、图纸、上次怎么修的')}</h3>
        <p>{L(lang,
          'Photograph a nameplate and get the specification and spare-parts list back. Search years of fault notes, drawings and manuals in one place, on site and offline.',
          'Foto plat nama dan dapatkan spesifikasi serta senarai alat ganti. Cari nota kerosakan, lukisan dan manual bertahun-tahun di satu tempat, di tapak dan luar talian.',
          '拍一张铭牌，规格和备件清单就回来了。多年的故障记录、图纸、手册在一个地方搜，现场离线也能用。')}</p>
      </article>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{L(lang,'Six jobs it does every day','Enam kerja setiap hari','每天干的六件事')}</p>
      <h2>{L(lang,'Not conversation. Deliverables.','Bukan perbualan. Hasil kerja.','不是聊天，是交付物')}</h2>
      <p class="lead">{L(lang,
        'Each skill leaves something you can send, file or act on: a message, a minute, a report, a drawing pack, a maintenance history.',
        'Setiap kemahiran meninggalkan sesuatu yang boleh dihantar, difail atau ditindak: mesej, minit, laporan, pakej lukisan, sejarah penyelenggaraan.',
        '每个技能都留下能发、能归档、能执行的东西：一条消息、一份纪要、一份报告、一套图纸、一段维修历史。')}</p>
    </div>
    <div class="grid-3">
      <article class="card"><div class="icon">☀</div><h3>{L(lang,'Morning brief','Taklimat pagi','晨报')}</h3><p>{L(lang,'Today’s meetings, overdue items, mill numbers and the three decisions waiting for you — one message before 7 am.','Mesyuarat hari ini, perkara tertunggak, angka kilang dan tiga keputusan yang menunggu — satu mesej sebelum 7 pagi.','今天的会议、逾期事项、工厂数字，以及等你拍板的三件事——早上 7 点前一条消息。')}</p></article>
      <article class="card"><div class="icon">✎</div><h3>{L(lang,'Meeting minutes','Minit mesyuarat','会议纪要')}</h3><p>{L(lang,'Record, transcribe, separate decisions from discussion, assign owners and dates, then file it to the client or mill dossier.','Rakam, transkrip, asingkan keputusan daripada perbincangan, tetapkan pemilik dan tarikh, kemudian simpan ke dosier klien atau kilang.','录音、转写、把决定和讨论分开，落到责任人和日期，再归档到客户或油厂档案。')}</p></article>
      <article class="card"><div class="icon">▤</div><h3>{L(lang,'Documents &amp; photos','Dokumen &amp; foto','文档与照片')}</h3><p>{L(lang,'Reads PDFs, drawings, contracts, nameplates and handwritten notes on the box, and pulls out dates, quantities, penalties and part numbers.','Membaca PDF, lukisan, kontrak, plat nama dan nota tulisan tangan pada kotak, serta mengeluarkan tarikh, kuantiti, penalti dan nombor alat ganti.','在本机读 PDF、图纸、合同、铭牌和手写笔记，抽出日期、数量、罚则和零件号。')}</p></article>
      <article class="card"><div class="icon">▦</div><h3>{L(lang,'Reports &amp; proposals','Laporan &amp; cadangan','报告与方案')}</h3><p>{L(lang,'Board notes, site reports, proposals and quotations in your format, delivered as Word or PDF with your letterhead.','Nota lembaga, laporan tapak, cadangan dan sebut harga dalam format anda, dihantar sebagai Word atau PDF dengan kepala surat anda.','董事会简报、现场报告、方案与报价，按你的格式出 Word 或 PDF，带你的信头。')}</p></article>
      <article class="card"><div class="icon">A/文</div><h3>{L(lang,'Bilingual work','Kerja dwibahasa','双语工作')}</h3><p>{L(lang,'Draft in English, Bahasa Malaysia or Chinese, and keep names, numbers and clause references identical across all three.','Draf dalam bahasa Inggeris, Bahasa Malaysia atau Cina, dan kekalkan nama, angka serta rujukan fasal sama dalam ketiga-tiga bahasa.','英文、马来文或中文起草，三个版本的人名、数字、条款编号保持一致。')}</p></article>
      <article class="card"><div class="icon">↻</div><h3>{L(lang,'Maintenance memory','Memori penyelenggaraan','维修记忆')}</h3><p>{L(lang,'A searchable history of equipment, faults, parts and fixes — so the answer does not leave when the engineer does.','Sejarah peralatan, kerosakan, alat ganti dan pembaikan yang boleh dicari — supaya jawapan tidak hilang bila jurutera berhenti.','设备、故障、备件、修法的可检索历史——工程师走了，答案还在。')}</p></article>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{L(lang,'Local where it matters','Tempatan pada bahagian yang penting','该本地的部分，就本地')}</p>
      <h2>{L(lang,'Your files stay in the mill','Fail anda kekal di kilang','你的文件留在厂里')}</h2>
      <p class="lead">{L(lang,
        'A cloud chatbot is convenient until the document is a contract, a drawing or a recording of a board meeting. This box is designed around that line.',
        'Chatbot awan mudah sehingga dokumen itu ialah kontrak, lukisan atau rakaman mesyuarat lembaga. Kotak ini direka mengikut garis itu.',
        '云端聊天机器人很方便——直到你要处理的是合同、图纸或董事会录音。这台盒子的设计，就是围绕这条界线。')}</p>
    </div>
    <div class="table-wrap">
      <table>
        <thead><tr><th></th><th>{L(lang,'Cloud chatbot','Chatbot awan','云聊天机器人')}</th><th>{L(lang,'KSTS assistant','Pembantu KSTS','KSTS 助理')}</th></tr></thead>
        <tbody>
          <tr><td><b>{L(lang,'Documents and drawings','Dokumen dan lukisan','文档与图纸')}</b></td><td>{L(lang,'Uploaded to a platform','Dimuat naik ke platform','上传到平台')}</td><td>{L(lang,'Stay on the box','Kekal dalam kotak','留在盒子里')}</td></tr>
          <tr><td><b>{L(lang,'Meeting recordings and voice notes','Rakaman mesyuarat dan nota suara','会议录音与语音')}</b></td><td>{L(lang,'Sent to a service','Dihantar ke perkhidmatan','发给服务商')}</td><td>{L(lang,'Transcribed on the box','Ditranskrip dalam kotak','本机转写')}</td></tr>
          <tr><td><b>{L(lang,'Answering engine','Enjin jawapan','回答引擎')}</b></td><td>{L(lang,'Vendor cloud only','Awan vendor sahaja','只有厂商云')}</td><td>{L(lang,'Encrypted cloud model, or optional local model','Model awan tersulit, atau model tempatan pilihan','加密云模型，可选本地模型')}</td></tr>
          <tr><td><b>{L(lang,'Memory of your business','Memori perniagaan anda','你的生意记忆')}</b></td><td>{L(lang,'Locked in a chat account','Terkunci dalam akaun chat','锁在聊天账号里')}</td><td>{L(lang,'Local Excel ledgers and dossiers you can open','Lejar dan dosier Excel tempatan yang boleh dibuka','本地 Excel 台账与档案，随时打开')}</td></tr>
          <tr><td><b>{L(lang,'Output','Output','输出')}</b></td><td>{L(lang,'A chat answer','Jawapan chat','一段聊天回答')}</td><td>{L(lang,'Word, PDF, Excel with your letterhead','Word, PDF, Excel dengan kepala surat anda','带你信头的 Word、PDF、Excel')}</td></tr>
          <tr><td><b>{L(lang,'Who supports it','Siapa menyokong','谁来支持')}</b></td><td>{L(lang,'A ticket queue','Baris tiket','工单队列')}</td><td>{L(lang,'KSTS in Sabah, same team that built it','KSTS di Sabah, pasukan yang sama membinanya','沙巴 KSTS，原班团队')}</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="keep-open">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{L(lang,'Before you compare prices','Sebelum anda bandingkan harga','比价之前')}</p>
      <h2>{L(lang,'Same class of box. A different brain inside.','Kotak kelas sama. Otak yang berbeza di dalam.','同样是算力盒子，里面装的东西不一样。')}</h2>
      <p class="lead">{L(lang,
        'Search Taobao, JD or Amazon and you will find compact computers and “AI boxes” at many prices. The processor and memory are commodity — anyone can price them. What is not commodity is what sits on top: the method, the skills, and the ability to turn a new job into a new skill.',
        'Cari di Taobao, JD atau Amazon dan anda akan jumpa komputer padat serta “kotak AI” pada pelbagai harga. Pemproses dan memori ialah komoditi — sesiapa boleh semak harganya. Yang bukan komoditi ialah apa yang duduk di atasnya: kaedah, kemahiran, dan keupayaan menukar kerja baharu menjadi kemahiran baharu.',
        '在淘宝、京东、亚马逊搜一圈，你一定能找到各种价位的小主机和“AI 盒子”。处理器和内存是标准件——谁都能查价。不是标准件的，是上面那层：方法论、技能，以及把一件新活变成新技能的能力。')}</p>
    </div>
    <div class="grid-3" style="margin-bottom:26px">
      <article class="card">
        <p class="tag">{L(lang,'01 · Method','01 · Kaedah','01 · 方法论')}</p>
        <h3>{L(lang,'Method, not prompts','Kaedah, bukan prompt','方法论，不是提示词')}</h3>
        <p>{L(lang,'A mill runs on routines: the morning position, the minutes, the site report, the quotation, the repair history. Each is a defined procedure with inputs, outputs and checks — not a blank chat where the answer depends on who typed the question.','Kilang berjalan atas rutin: kedudukan pagi, minit mesyuarat, laporan tapak, sebut harga, sejarah pembaikan. Setiap satu ialah prosedur yang ditetapkan dengan input, output dan semakan — bukan chat kosong yang jawapannya bergantung pada siapa yang menaip.','油厂靠一套套流程运转：晨报、会议纪要、现场报告、报价、维修记录。每一件都有明确的输入、输出和检查项——不是打开一个空白对话框，答案取决于今天是谁在问。')}</p>
      </article>
      <article class="card">
        <p class="tag">{L(lang,'02 · Skills','02 · Kemahiran','02 · 技能库')}</p>
        <h3>{L(lang,'A skill library, not a blank app','Pustaka kemahiran, bukan aplikasi kosong','技能库，不是一个空 App')}</h3>
        <p>{L(lang,'Document and drawing reading, voice transcription, Word/PDF/Excel output, three-language consistency and maintenance memory are installed and configured for your templates before delivery.','Pembacaan dokumen dan lukisan, transkripsi suara, output Word/PDF/Excel, ketekalan tiga bahasa dan memori penyelenggaraan dipasang serta dikonfigurasi untuk templat anda sebelum penghantaran.','读文档图纸、语音转写、出 Word/PDF/Excel、三语口径一致、维修记忆，交付前就装好，并按你的模板配好。')}</p>
      </article>
      <article class="card">
        <p class="tag">{L(lang,'03 · It learns','03 · Ia belajar','03 · 会学习')}</p>
        <h3>{L(lang,'It learns new agent skills','Ia belajar kemahiran ejen baharu','它会学新的智能体技能')}</h3>
        <p>{L(lang,'When a new recurring job appears, the working procedure is written as a new agent skill, tested on real cases, reviewed and versioned. The next time anyone asks, the box follows the same steps — no waiting for a vendor release.','Apabila kerja berulang baharu muncul, prosedur kerjanya ditulis sebagai kemahiran ejen baharu, diuji pada kes sebenar, disemak dan diberi versi. Kali seterusnya sesiapa bertanya, kotak mengikut langkah yang sama — tanpa menunggu keluaran vendor.','出现新的重复性工作，就把做对的步骤写成一项新技能，用真实案例测过、复核后留版本。下次任何人再问，盒子按同一套步骤执行——不用等厂商发新版。')}</p>
      </article>
    </div>
    <div class="table-wrap">
      <table>
        <thead><tr><th>{L(lang,'What you are comparing','Apa yang dibandingkan','比什么')}</th><th>{L(lang,'A box bought online','Kotak yang dibeli dalam talian','网上买一台盒子')}</th><th>{L(lang,'KSTS assistant','Pembantu KSTS','KSTS 助理')}</th></tr></thead>
        <tbody>
          <tr><td><b>{L(lang,'What arrives','Apa yang tiba','到手是什么')}</b></td><td>{L(lang,'Hardware, a manual, maybe a trial account','Perkakasan, manual, mungkin akaun percubaan','硬件、说明书，也许一个试用账号')}</td><td>{L(lang,'The same class of hardware, plus skills configured for mill work and your templates','Perkakasan kelas sama, ditambah kemahiran yang dikonfigurasi untuk kerja kilang dan templat anda','同类硬件，加上按油厂工作配好的技能和你的模板')}</td></tr>
          <tr><td><b>{L(lang,'A new recurring job','Kerja berulang baharu','来了新活')}</b></td><td>{L(lang,'You rewrite the prompt; the answer depends on who asks','Anda tulis prompt baharu; jawapan bergantung pada siapa bertanya','每次重写提示词，答得好不好看人')}</td><td>{L(lang,'Saved as a skill with steps and checks; the same result next time','Disimpan sebagai kemahiran dengan langkah dan semakan; hasil sama lain kali','固化成技能，带步骤和校验，下次结果一致')}</td></tr>
          <tr><td><b>{L(lang,'Who sets it up','Siapa yang menyediakannya','谁来装')}</b></td><td>{L(lang,'You, or whoever your IT person can find on a forum','Anda, atau sesiapa yang dicari pasukan IT anda di forum','你自己，或 IT 同事在网上找教程')}</td><td>{L(lang,'KSTS: one week of setup, half-day commissioning, 30-day review','KSTS: seminggu persediaan, pentauliahan separuh hari, semakan 30 hari','KSTS：一周配置、半天上线、30 天复盘')}</td></tr>
          <tr><td><b>{L(lang,'Language','Bahasa','语言')}</b></td><td>{L(lang,'English or Chinese interface; Bahasa Malaysia rarely supported','Antara muka Inggeris atau Cina; Bahasa Malaysia jarang disokong','英文或中文界面，几乎不支持马来文')}</td><td>{L(lang,'English, Bahasa Malaysia and Chinese, including the documents it produces','Inggeris, Bahasa Malaysia dan Cina, termasuk dokumen yang dihasilkan','英文、马来文、中文，连产出的文档也是')}</td></tr>
          <tr><td><b>{L(lang,'Mill context','Konteks kilang','油厂场景')}</b></td><td>{L(lang,'Generic chat: no POME, MPOB, DOSH or estate workflow','Chat generik: tiada POME, MPOB, DOSH atau aliran kerja estet','通用聊天，不懂 POME、MPOB、DOSH 和园丘流程')}</td><td>{L(lang,'Reports, minutes, drawings, quotations and maintenance history built around a mill','Laporan, minit mesyuarat, lukisan, sebut harga dan sejarah penyelenggaraan dibina untuk kilang','报告、纪要、图纸、报价、维修历史，都按油厂的做法搭')}</td></tr>
          <tr><td><b>{L(lang,'Your documents','Dokumen anda','你的文件')}</b></td><td>{L(lang,'Depends on the app you install; usually uploaded to a cloud','Bergantung pada aplikasi yang anda pasang; biasanya dimuat naik ke awan','看你装什么软件，多数要传到云上')}</td><td>{L(lang,'Read and transcribed on the box; only the question text leaves, over TLS','Dibaca dan ditranskrip dalam kotak; hanya teks soalan keluar, melalui TLS','在本机读、在本机转写；只有提问的文字经 TLS 发出')}</td></tr>
          <tr><td><b>{L(lang,'AI account and payment','Akaun AI dan pembayaran','AI 账号与付款')}</b></td><td>{L(lang,'You register, top up and pay a foreign provider','Anda mendaftar, tambah nilai dan bayar penyedia luar negara','你自己注册、充值、付外汇')}</td><td>{L(lang,'Included in the service; no model account, no foreign card, no token maths','Termasuk dalam perkhidmatan; tiada akaun model, tiada kad asing, tiada kiraan token','含在服务里：不用模型账号、不用外币卡、不用算 token')}</td></tr>
          <tr><td><b>{L(lang,'When something breaks','Bila rosak','坏了怎么办')}</b></td><td>{L(lang,'Cross-border return, weeks without the unit','Pemulangan merentas sempadan, berminggu tanpa unit','跨境寄修，几周没有机器用')}</td><td>{L(lang,'KSTS in Sabah: first-line support, spare parts, 12-month warranty','KSTS di Sabah: sokongan barisan pertama, alat ganti, jaminan 12 bulan','沙巴 KSTS：一线支持、备件、12 个月质保')}</td></tr>
          <tr><td><b>{L(lang,'Invoice and tax','Invois dan cukai','发票与税')}</b></td><td>{L(lang,'Import, customs and an overseas payment','Import, kastam dan pembayaran luar negara','进口、报关、境外付款')}</td><td>{L(lang,'A Malaysian invoice; KSTS handles SST','Invois Malaysia; KSTS menguruskan SST','马来西亚本地发票，KSTS 处理 SST')}</td></tr>
          <tr><td><b>{L(lang,'Year 2 and year 3','Tahun kedua dan ketiga','第二、三年')}</b></td><td>{L(lang,'Unknown; app subscriptions and prices change','Tidak diketahui; langganan aplikasi dan harga berubah','不确定，App 订阅和价格都会变')}</td><td>{L(lang,'A stated annual service fee; on-device work keeps running if you do not renew','Yuran perkhidmatan tahunan yang dinyatakan; kerja dalam kotak terus berjalan jika tidak diperbaharui','明确写出的年服务费；不续费，本机功能照常跑')}</td></tr>
        </tbody>
      </table>
    </div>
    <p class="small" style="margin-top:18px">{L(lang,
      'We are not claiming the hardware is unique — it is not. The difference is the configuration, the language, the local support and the data boundary: the parts a product listing cannot show you.',
      'Kami tidak mendakwa perkakasannya unik — ia tidak unik. Bezanya ialah konfigurasi, bahasa, sokongan tempatan dan sempadan data: bahagian yang tidak dapat ditunjukkan oleh senarai produk.',
      '我们没说这台硬件独一无二——它不是。差别在配置、语言、本地支持和数据边界：这些是商品详情页给你看不了的部分。')}</p>
    <div class="sec-head" style="margin-top:44px">
      <p class="eyebrow">{L(lang,'Six questions','Enam soalan','六个问题')}</p>
      <h2>{L(lang,'Ask any seller these six — including us','Tanya mana-mana penjual enam soalan ini — termasuk kami','拿这六个问题去问任何卖家，包括我们')}</h2>
    </div>
    <div class="grid-2" style="gap:20px 44px">
      <ul class="checks" style="margin:0">
        <li>{L(lang,'Who configures it for my documents and templates?','Siapa yang mengkonfigurasinya untuk dokumen dan templat saya?','谁按我的文档和模板把它配好？')}</li>
        <li>{L(lang,'Who trains my staff, in Bahasa Malaysia, on site?','Siapa yang melatih kakitangan saya, dalam Bahasa Malaysia, di tapak?','谁用马来文、到我厂里培训我的员工？')}</li>
        <li>{L(lang,'Where do my contracts and meeting recordings go?','Ke mana kontrak dan rakaman mesyuarat saya pergi?','我的合同和会议录音去了哪里？')}</li>
      </ul>
      <ul class="checks" style="margin:0">
        <li>{L(lang,'What exactly do I pay in year two and year three?','Apakah sebenarnya yang saya bayar pada tahun kedua dan ketiga?','第二、三年我到底要付多少钱？')}</li>
        <li>{L(lang,'Who answers the phone when it stops working?','Siapa yang menjawab telefon apabila ia berhenti berfungsi?','它坏了，电话打给谁？')}</li>
        <li>{L(lang,'If I stop paying, can I still take my dossiers with me?','Jika saya berhenti membayar, bolehkah saya masih membawa dosier saya?','我不再付费，我的档案还能不能拿走？')}</li>
      </ul>
    </div>
    <p class="small" style="margin-top:18px">{L(lang,
      'If another seller answers all six, compare on price. If not, the saving is in the wrong place.',
      'Jika penjual lain menjawab kesemuanya, bandingkan harga. Jika tidak, penjimatan itu berada di tempat yang salah.',
      '如果别家六个问题都答得上，那就比价格。答不上，省下的钱就省错了地方。')}</p>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{L(lang,'The appliance','Perkakas','整机')}</p>
      <h2>{L(lang,'A box, not an IT project','Sebuah kotak, bukan projek IT','一台盒子，不是一个 IT 项目')}</h2>
      <p class="lead">{L(lang,
        'A compact industrial appliance that sits on a desk, in a control room or inside a panel. No server room, no rack, no cooling upgrade, no new software stack for your IT team to learn.',
        'Perkakas industri padat yang duduk di atas meja, di bilik kawalan atau dalam panel. Tiada bilik pelayan, tiada rak, tiada naik taraf penyejukan, tiada timbunan perisian baharu untuk dipelajari pasukan IT anda.',
        '一台紧凑的工业整机，放桌上、控制室或柜内都行。不用机房、不用机架、不用改造空调，也不用你的 IT 团队学一套新系统。')}</p>
    </div>
    <div class="grid-2" style="gap:20px 44px">
      <ul class="checks" style="margin:0">
        <li>{L(lang,'One appliance, no server room','Satu perkakas, tiada bilik pelayan','一台整机，不用机房')}</li>
        <li>{L(lang,'Runs from a normal office power point','Berjalan dari soket kuasa pejabat biasa','普通办公室电源就能跑')}</li>
        <li>{L(lang,'Works with the network and messaging app you already use','Berfungsi dengan rangkaian dan aplikasi mesej sedia ada','接你现有的网络和聊天工具')}</li>
      </ul>
      <ul class="checks" style="margin:0">
        <li>{L(lang,'Documents and recordings processed on the appliance','Dokumen dan rakaman diproses pada perkakas','文档与录音在本机处理')}</li>
        <li>{L(lang,'Remote updates and backup handled by KSTS','Kemas kini dan sandaran jauh diurus oleh KSTS','远程更新与备份由 KSTS 负责')}</li>
        <li>{L(lang,'Desktop or panel mounting','Atas meja atau panel','桌面或柜内安装')}</li>
      </ul>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{L(lang,'What stays local','Apa yang kekal tempatan','什么留在本地')}</p>
      <h2>{L(lang,'The line we do not cross','Garis yang kami tidak lintasi','我们不越过的那条线')}</h2>
    </div>
    <div class="grid-2">
      <article class="card">
        <h3>{L(lang,'On the box','Dalam kotak','留在盒子里')}</h3>
        <ul class="checks">
          <li>{L(lang,'Documents, drawings, contracts and photos','Dokumen, lukisan, kontrak dan foto','文档、图纸、合同、照片')}</li>
          <li>{L(lang,'Meeting recordings and voice notes — transcribed locally','Rakaman mesyuarat dan nota suara — ditranskrip secara tempatan','会议录音与语音——本机转写')}</li>
          <li>{L(lang,'Client dossiers, ledgers and maintenance history','Dosier klien, lejar dan sejarah penyelenggaraan','客户档案、台账、维修历史')}</li>
        </ul>
      </article>
      <article class="card">
        <h3>{L(lang,'To the model','Ke model','发给模型的')}</h3>
        <ul class="checks">
          <li>{L(lang,'Only the text needed to answer the question, over TLS','Hanya teks yang diperlukan untuk menjawab soalan, melalui TLS','只为回答问题所需的文字，经 TLS 加密')}</li>
          <li>{L(lang,'No file library uploaded wholesale','Tiada pustaka fail dimuat naik secara pukal','不会整库上传文件')}</li>
          <li>{L(lang,'A fully local model can be supplied where required; speed and quality are lower','Model tempatan sepenuhnya boleh dibekalkan jika diperlukan; kelajuan dan kualiti lebih rendah','如必须完全本地，可配本地模型；速度与效果会低一些')}</li>
        </ul>
      </article>
    </div>
    <p class="small" style="margin-top:18px">{L(lang,
      'We do not use your files to train models. Cloud model usage is either passed through at cost or included in the support plan — it is stated in the quotation, not hidden in a subscription.',
      'Kami tidak menggunakan fail anda untuk melatih model. Penggunaan model awan sama ada dibilkan pada kos atau termasuk dalam pelan sokongan — dinyatakan dalam sebut harga, bukan tersembunyi dalam langganan.',
      '我们不用你的文件训练模型。云模型用量按成本实报，或含在支持方案里——写在报价单上，不藏在订阅里。')}</p>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{L(lang,'How it is deployed','Cara ia dilaksanakan','怎么部署')}</p>
      <h2>{L(lang,'Four steps, two weeks','Empat langkah, dua minggu','四步，两周')}</h2>
    </div>
    <div class="steps" style="grid-template-columns:repeat(4,1fr)">
      <div class="step"><b>{L(lang,'30-minute call','Panggilan 30 minit','30 分钟通话')}</b><span>{L(lang,'Pick the three jobs that cost you the most time.','Pilih tiga kerja yang paling banyak mengambil masa.','挑出最耗你时间的三件事。')}</span></div>
      <div class="step"><b>{L(lang,'One week of setup','Seminggu persediaan','一周配置')}</b><span>{L(lang,'Connect WhatsApp or WeChat, load 10–20 documents, drawings and your templates.','Sambung WhatsApp atau WeChat, muat 10–20 dokumen, lukisan dan templat anda.','接 WhatsApp 或微信，导入 10–20 份文档、图纸和你的模板。')}</span></div>
      <div class="step"><b>{L(lang,'Half-day commissioning','Pentauliahan separuh hari','半天上线')}</b><span>{L(lang,'On site or remote. Test with real questions from your own mill.','Di tapak atau jauh. Uji dengan soalan sebenar dari kilang anda.','现场或远程，用你自己厂里的真实问题试。')}</span></div>
      <div class="step"><b>{L(lang,'30-day review','Semakan 30 hari','30 天复盘')}</b><span>{L(lang,'Measure what changed; decide which skills to add next.','Ukur apa yang berubah; tentukan kemahiran seterusnya.','量一下变了什么，再定下一步加什么技能。')}</span></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">{L(lang,'Engagement','Kerjasama','合作方式')}</p>
      <h2>{L(lang,'One mill, a group, or a consultancy','Satu kilang, kumpulan, atau firma perunding','单厂、集团，或咨询公司')}</h2>
    </div>
    <div class="grid-3">
      <article class="card">
        <p class="tag">{L(lang,'Single mill','Kilang tunggal','单厂')}</p>
        <h3>{L(lang,'One appliance, two seats','Satu perkakas, dua tempat duduk','一台整机，两个席位')}</h3>
        <p>{L(lang,'Three core skills, your templates, 12-month hardware warranty and remote support.','Tiga kemahiran teras, templat anda, jaminan perkakasan 12 bulan dan sokongan jauh.','三个核心技能、你的模板、12 个月硬件质保与远程支持。')}</p>
      </article>
      <article class="card">
        <p class="tag">{L(lang,'Mill group','Kumpulan kilang','集团')}</p>
        <h3>{L(lang,'One dossier per mill','Satu dosier setiap kilang','每厂一份档案')}</h3>
        <p>{L(lang,'A group roll-up, standard monthly report pack and a shared method across sites.','Gabungan kumpulan, pakej laporan bulanan standard dan kaedah dikongsi merentas tapak.','集团汇总、标准月报包，各厂共用一套方法。')}</p>
      </article>
      <article class="card">
        <p class="tag">{L(lang,'Consulting firm','Firma perunding','咨询公司')}</p>
        <h3>{L(lang,'Your brand, your method','Jenama anda, kaedah anda','你的品牌，你的方法')}</h3>
        <p>{L(lang,'Client dossiers, proposal templates and an optional white-label panel for your own brand.','Dosier klien, templat cadangan dan panel label putih pilihan untuk jenama anda.','客户档案、方案模板，可选白标面板，挂你自己的品牌。')}</p>
      </article>
    </div>
    <p class="small" style="margin-top:18px">{L(lang,
      'Quoted after scoping. Hardware, seats, deployment and support are itemised separately; there is no mandatory cloud subscription.',
      'Sebut harga selepas penilaian skop. Perkakasan, tempat duduk, pelaksanaan dan sokongan disenaraikan berasingan; tiada langganan awan wajib.',
      '按调研范围报价。硬件、席位、部署、支持分项列；没有强制云订阅。')}</p>
  </div>
</section>

<section class="alt">
  <div class="wrap" style="text-align:center;max-width:820px">
    <p class="eyebrow">{L(lang,'See it on the box','Lihat pada kotak','在盒子上看')}</p>
    <h2>{L(lang,'Bring one document and one real question','Bawa satu dokumen dan satu soalan sebenar','带一份文档、一个真实问题来')}</h2>
    <p class="lead" style="margin:0 auto 26px">{L(lang,
      'We will run it live on the appliance, not on a slide. Thirty minutes is enough to know whether it fits the way your mill or practice actually works.',
      'Kami akan jalankannya secara langsung pada perkakas, bukan pada slaid. Tiga puluh minit cukup untuk tahu sama ada ia sesuai dengan cara kilang atau amalan anda bekerja.',
      '我们当场在整机上跑，不放 PPT。三十分钟，足够判断它合不合你厂里或你公司的实际干法。')}</p>
    <p><a class="btn" href="contact.html">{L(lang,'Book a 30-minute demo','Tempah demo 30 minit','预约 30 分钟演示')}</a>
       <a class="btn ghost" style="margin-left:8px" href="mailto:k.s.t.s_sabah@hotmail.com?subject=KSTS%20AI%20assistant%20demo">{L(lang,'Email KSTS','E-mel KSTS','发邮件给 KSTS')}</a></p>
    <p class="small" style="margin-top:18px">{L(lang,
      'WhatsApp +60 13-883 3833 · KSTS K. S. Technical Services, Telupid, Sabah',
      'WhatsApp +60 13-883 3833 · KSTS K. S. Technical Services, Telupid, Sabah',
      'WhatsApp +60 13-883 3833 · KSTS K. S. Technical Services，沙巴 Telupid')}</p>
  </div>
</section>
"""
