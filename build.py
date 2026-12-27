"""Builds the website: python build.py. Edit the texts here, not in the HTML files."""
import html
import json
import pathlib

SITE = "https://scorp122.github.io"
EMAIL = "andranikfreelance1@gmail.com"
UPWORK = "https://www.upwork.com/freelancers/~011b4fb087f5797cb9"
CULTS = "https://cults3d.com/en/users/andranik122/3d-models"
GITHUB = "https://github.com/scorp122"
ROOT = pathlib.Path(__file__).parent
NAMES = {"en": "English", "ru": "Русский", "hy": "Հայերեն"}
HOME = {"en": "/", "ru": "/ru/", "hy": "/hy/"}

T = {
"en": dict(
  name="Kayts Labs", role="Hardware R&D workshop",
  title="Kayts Labs | Hardware prototypes, electronics and firmware",
  desc="Kayts Labs is a hardware R&D workshop for clients worldwide: device prototypes, electronics, ESP32 and STM32 firmware, Raspberry Pi software and 3D-printed enclosures.",
  nav=["Services", "Projects", "How we work", "Contact"],
  h1="Hardware prototypes, from idea to working device",
  lead="Kayts Labs is a small R&D workshop. Electronics, firmware, enclosure and printed parts are made under one roof, so they fit together.",
  cta="Discuss your project", see="See projects",
  parts=["Display and controller", "Printed enclosure", "Motors and wheels", "Battery"],
  hero_alt="Exploded render of a small robot: display board, printed enclosure, motors, wheels and battery",
  hero_cap="Pip, one of our own designs. Electronics are running, the body is designed and not built yet.",
  facts=[("12 years", "in embedded systems"), ("10 years", "of 3D printing"), ("6 printers", "for enclosures and test parts"), ("Worldwide", "remote work, parcels by courier")],
  s_h="Services",
  services=[("Prototype development", "For startups, inventors and small manufacturers who need a first working unit.",
             ["Choice of parts and wiring plan", "Breadboard and hand-soldered units", "Firmware and enclosure as one design"], ""),
            ("Firmware", "New firmware for your board, or a repair of code that crashes, resets or loses its connection.",
             ["ESP32 and STM32, Arduino or ESP-IDF", "Wi-Fi, Bluetooth LE, MQTT, web dashboards", "Tests and written setup guide"], "/esp32-firmware/"),
            ("Enclosures and parts", "Cases, brackets and mounts designed around the real board and its connectors.",
             ["Fusion 360, STEP and STL files", "Printed test parts before you commit", "PLA, PETG, ABS/ASA and TPU"], "/enclosure-design/")],
  more="Details", print_t="Need printed parts only?", print_l="See the 3D printing service",
  w_h="Selected projects", w_t="Our own projects, with open code and design files. They are not client work.", code="View on GitHub",
  projects=[("Robot Node", "Android phone as the onboard computer of a drone or rover. It detects objects with its camera, talks to the flight controller and serves a ground station page to any browser.",
             "Java, MAVLink, ArduPilot, PX4, YOLOv8", "The app is built and its core tested on every change. Flight logic was tested in the ArduPilot simulator.", "robot-node.webp", "robot-node"),
            ("Pip, a cartoon robot", "Desk robot with an animated face that reacts to movement, location and what its camera sees. Drives from a phone; the printable body has 13 parts.",
             "ESP32-S3, ESP-IDF, LVGL, IMU, GPS, camera", "Runs on the board with 53 self-checks. The rover body is not built yet.", "pip-screens.webp", "pip-rover"),
            ("Grow box controller", "Climate and watering control that keeps plants safe when a sensor fails, the clock is wrong or the power returns.",
             "ESP32-S3, ESP-IDF, FreeRTOS, web dashboard, Telegram", "Control logic is tested on every change.", "growbox-card.webp", "growbox-controller"),
            ("Sensor board enclosure", "Two-part case generated from parameters. Change the board size and it rebuilds and checks its own fit.",
             "CadQuery, Python, STEP, STL", "Geometry is checked automatically. Not printed yet.", "enclosure.webp", "sensor-board-enclosure")],
  models="Our 3D models on Cults3D",
  h_h="How a project runs",
  steps=[("Brief", "You describe the device, or send code, photos or a sketch. We reply with questions."),
         ("Fixed quote", "You get the scope, price and schedule in writing. Larger projects are split into milestones."),
         ("Build and test", "You see progress in photos, video or test logs, and problems as soon as we find them."),
         ("Handover", "You receive source code, design files, a guide and a list of what was tested and what was not.")],
  q_h="Common questions",
  faq=[("Who is behind Kayts Labs?", "A small workshop in Armenia, led by an embedded systems engineer with 12 years of experience. You get the full name and details before you sign or pay anything."),
       ("Who owns the result?", "You do. After payment, the code and design files made for you are yours."),
       ("Can you sign an NDA?", "Yes, after reading it."),
       ("How do we communicate?", "In writing, in English, Russian or Armenian. You always have a record of what was agreed."),
       ("Do you use AI?", "Yes, as a tool, together with automated builds and tests. If your project doesn't allow it, tell us before we start."),
       ("Where are you based?", "In Armenia. Firmware and design work is remote, and prototypes travel by courier. Your board can be shipped to us."),
       ("Can you make more than one?", "Yes, small series of printed parts and hand-built units. For larger numbers you get files that a manufacturer can use.")],
  c_h="Tell us about your device", c_t="Useful to include: what it should do, the board or parts you have, how many units, and your deadline.",
  mail="Email us", up="Hire us on Upwork", foot="Armenia, working worldwide", built="Built with"),
"ru": dict(
  name="Kayts Labs", role="Мастерская разработки устройств",
  title="Kayts Labs | Прототипы устройств, электроника и прошивки",
  desc="Kayts Labs, мастерская разработки устройств: прототипы устройств, электроника, прошивки для ESP32 и STM32, программы для Raspberry Pi и корпуса, напечатанные на 3D-принтере.",
  nav=["Услуги", "Проекты", "Как мы работаем", "Контакты"],
  h1="Прототипы устройств: от идеи до рабочего образца",
  lead="Kayts Labs — небольшая мастерская разработки. Электроника, прошивка, корпус и печатные детали делаются в одном месте, поэтому подходят друг к другу.",
  cta="Обсудить проект", see="Смотреть проекты",
  parts=["Дисплей и контроллер", "Печатный корпус", "Моторы и колёса", "Аккумулятор"],
  hero_alt="Покомпонентный рендер небольшого робота: плата с дисплеем, корпус, моторы, колёса и аккумулятор",
  hero_cap="Pip, наша собственная разработка. Электроника работает, корпус спроектирован, но ещё не собран.",
  facts=[("12 лет", "во встраиваемых системах"), ("10 лет", "опыта 3D-печати"), ("6 принтеров", "для корпусов и пробных деталей"), ("Весь мир", "работа удалённо, посылки курьером")],
  s_h="Услуги",
  services=[("Разработка прототипа", "Для стартапов, изобретателей и небольших производств, которым нужен первый рабочий образец.",
             ["Подбор компонентов и схема подключения", "Сборка на макетной плате и пайка", "Прошивка и корпус как единое целое"], ""),
            ("Прошивки", "Новая прошивка для вашей платы или исправление кода, который зависает, перезагружается или теряет связь.",
             ["ESP32 и STM32, Arduino или ESP-IDF", "Wi-Fi, Bluetooth LE, MQTT, веб-панели", "Тесты и инструкция по установке"], ""),
            ("Корпуса и детали", "Корпуса, крепления и кронштейны под реальную плату и её разъёмы.",
             ["Fusion 360, файлы STEP и STL", "Пробная печать до большого заказа", "PLA, PETG, ABS/ASA и TPU"], "")],
  more="Подробнее", print_t="Нужна только печать?", print_l="Напишите нам",
  w_h="Избранные проекты", w_t="Наши собственные проекты с открытым кодом и файлами (на английском). Это не заказы клиентов.", code="Открыть на GitHub",
  projects=[("Robot Node", "Android-телефон как бортовой компьютер дрона или ровера. Распознаёт объекты камерой, управляет полётным контроллером и показывает наземную станцию в любом браузере.",
             "Java, MAVLink, ArduPilot, PX4, YOLOv8", "Приложение собирается, а ядро тестируется при каждом изменении. Логика полёта проверена в симуляторе ArduPilot.", "robot-node.webp", "robot-node"),
            ("Pip, мультяшный робот", "Настольный робот с анимированным лицом. Реагирует на движение, местоположение и то, что видит камера. Управляется с телефона; печатный корпус из 13 деталей.",
             "ESP32-S3, ESP-IDF, LVGL, IMU, GPS, камера", "Работает на плате, 53 самопроверки. Корпус ровера ещё не собран.", "pip-screens.webp", "pip-rover"),
            ("Контроллер гроубокса", "Климат и полив, которые остаются безопасными при отказе датчика, сбое часов и после отключения питания.",
             "ESP32-S3, ESP-IDF, FreeRTOS, веб-панель, Telegram", "Логика управления тестируется при каждом изменении.", "growbox-card.webp", "growbox-controller"),
            ("Корпус для платы с датчиком", "Корпус из двух частей, заданный параметрами. Измените размер платы, и он перестроится и сам проверит посадку.",
             "CadQuery, Python, STEP, STL", "Геометрия проверяется автоматически. Ещё не напечатан.", "enclosure.webp", "sensor-board-enclosure")],
  models="Наши 3D-модели на Cults3D",
  h_h="Как идёт проект",
  steps=[("Задача", "Вы описываете устройство или присылаете код, фото или эскиз. Мы задаём вопросы."),
         ("Фиксированная цена", "Вы письменно получаете объём работ, цену и сроки. Большие проекты делятся на этапы."),
         ("Сборка и тесты", "Вы видите ход работы на фото, видео или в логах и сразу узнаёте о проблемах."),
         ("Передача", "Вы получаете код, файлы, инструкцию и список того, что проверено, а что нет.")],
  q_h="Частые вопросы",
  faq=[("Кто стоит за Kayts Labs?", "Небольшая мастерская в Армении, которой руководит инженер встраиваемых систем с опытом 12 лет. Полное имя и реквизиты вы получите до подписания и оплаты."),
       ("Кому принадлежит результат?", "Вам. После оплаты код и файлы, сделанные для вас, ваши."),
       ("Подпишете NDA?", "Да, после прочтения."),
       ("Как мы общаемся?", "Письменно, на русском, армянском или английском. Все договорённости сохраняются. По-русски возможен и звонок."),
       ("Вы используете ИИ?", "Да, как инструмент, вместе с автоматическими сборками и тестами. Если в вашем проекте это запрещено, скажите до начала работы."),
       ("Где вы находитесь?", "В Армении. Прошивки и проектирование делаем удалённо, прототипы отправляем курьером. Вашу плату можно прислать нам."),
       ("Можно сделать несколько штук?", "Да, небольшие серии печатных деталей и собранных вручную устройств. Для больших тиражей вы получите файлы для производства.")],
  c_h="Расскажите о вашем устройстве", c_t="Полезно указать: что оно должно делать, какая есть плата или детали, сколько штук и к какому сроку.",
  mail="Написать на почту", up="Нанять нас на Upwork", foot="Армения, работаем по всему миру", built="Сделано с помощью"),
"hy": dict(
  name="Kayts Labs", role="Սարքերի մշակման արհեստանոց",
  title="Kayts Labs | Սարքերի նախատիպեր, էլեկտրոնիկա և ծրագրեր",
  desc="Kayts Labs՝ սարքերի մշակման արհեստանոց. սարքերի նախատիպեր, էլեկտրոնիկա, ծրագրեր ESP32, STM32 և Raspberry Pi սարքերի համար, 3D տպված իրաններ։",
  nav=["Ծառայություններ", "Նախագծեր", "Ինչպես ենք աշխատում", "Կապ"],
  h1="Սարքերի նախատիպեր՝ գաղափարից մինչև աշխատող նմուշ",
  lead="Kayts Labs-ը մշակումների փոքր արհեստանոց է։ Էլեկտրոնիկան, ծրագիրը, իրանը և տպված դետալները պատրաստվում են մեկ տեղում, ուստի համապատասխանում են իրար։",
  cta="Քննարկել նախագիծը", see="Տեսնել նախագծերը",
  parts=["Էկրան և կառավարիչ", "Տպված իրան", "Շարժիչներ և անիվներ", "Մարտկոց"],
  hero_alt="Փոքր ռոբոտի մասերը առանձին՝ էկրանով հարթակ, իրան, շարժիչներ, անիվներ և մարտկոց",
  hero_cap="Pip՝ մեր սեփական մշակումը։ Էլեկտրոնիկան աշխատում է, իրանը նախագծված է, բայց դեռ հավաքված չէ։",
  facts=[("12 տարի", "ներդրված համակարգերում"), ("10 տարի", "3D տպագրության փորձ"), ("6 տպիչ", "իրանների և փորձնական դետալների համար"), ("Ամբողջ աշխարհ", "հեռավար աշխատանք, առաքում սուրհանդակով")],
  s_h="Ծառայություններ",
  services=[("Նախատիպի մշակում", "Ստարտափների, գյուտարարների և փոքր արտադրողների համար, որոնց պետք է առաջին աշխատող նմուշը։",
             ["Բաղադրիչների ընտրություն և միացման սխեմա", "Հավաքում փորձնական հարթակի վրա և զոդում", "Ծրագիրն ու իրանը՝ որպես մեկ ամբողջություն"], ""),
            ("Ծրագրեր սարքերի համար", "Նոր ծրագիր Ձեր հարթակի համար կամ այն կոդի շտկում, որը կախվում է, վերագործարկվում կամ կորցնում կապը։",
             ["ESP32 և STM32, Arduino կամ ESP-IDF", "Wi-Fi, Bluetooth LE, MQTT, վեբ վահանակներ", "Թեստեր և տեղադրման ուղեցույց"], ""),
            ("Իրաններ և դետալներ", "Իրաններ, ամրակներ և հենակներ՝ իրական հարթակի և դրա միակցիչների չափերով։",
             ["Fusion 360, STEP և STL ֆայլեր", "Փորձնական տպագրություն մինչև մեծ պատվերը", "PLA, PETG, ABS/ASA և TPU"], "")],
  more="Մանրամասն", print_t="Պե՞տք է միայն տպագրություն։", print_l="Գրեք մեզ",
  w_h="Ընտրված նախագծեր", w_t="Մեր սեփական նախագծերն են՝ բաց կոդով և ֆայլերով (անգլերեն)։ Սրանք պատվերներ չեն։", code="Բացել GitHub-ում",
  projects=[("Robot Node", "Android հեռախոսը՝ որպես դրոնի կամ ռովերի համակարգիչ։ Տեսախցիկով ճանաչում է օբյեկտներ, կապվում թռիչքի կառավարիչին և բացում վերգետնյա կայանը ցանկացած դիտարկիչում։",
             "Java, MAVLink, ArduPilot, PX4, YOLOv8", "Հավելվածը հավաքվում, իսկ միջուկը թեստավորվում է ամեն փոփոխության ժամանակ։ Թռիչքի տրամաբանությունը ստուգված է ArduPilot սիմուլյատորում։", "robot-node.webp", "robot-node"),
            ("Pip՝ մուլտֆիլմային ռոբոտ", "Սեղանի ռոբոտ՝ շարժվող դեմքով, որն արձագանքում է շարժմանը, տեղադրությանը և տեսախցիկի տեսածին։ Կառավարվում է հեռախոսով, տպվող իրանն ունի 13 մաս։",
             "ESP32-S3, ESP-IDF, LVGL, IMU, GPS, տեսախցիկ", "Աշխատում է հարթակի վրա՝ 53 ինքնաստուգումով։ Ռովերի իրանը դեռ հավաքված չէ։", "pip-screens.webp", "pip-rover"),
            ("Ջերմոցային տուփի կառավարում", "Կլիմա և ոռոգում, որոնք անվտանգ են մնում սենսորի խափանման, ժամացույցի սխալի և հոսանքի անջատման դեպքում։",
             "ESP32-S3, ESP-IDF, FreeRTOS, վեբ վահանակ, Telegram", "Կառավարման տրամաբանությունը թեստավորվում է ամեն փոփոխության ժամանակ։", "growbox-card.webp", "growbox-controller"),
            ("Սենսորային հարթակի իրան", "Երկու մասից կազմված իրան՝ փոփոխվող չափերով։ Փոխեք հարթակի չափը, և այն կվերակառուցվի ու կստուգի համապատասխանությունը։",
             "CadQuery, Python, STEP, STL", "Երկրաչափությունը ստուգվում է ավտոմատ։ Դեռ տպված չէ։", "enclosure.webp", "sensor-board-enclosure")],
  models="Մեր 3D մոդելները Cults3D-ում",
  h_h="Ինչպես է ընթանում նախագիծը",
  steps=[("Առաջադրանք", "Դուք նկարագրում եք սարքը կամ ուղարկում կոդ, լուսանկար կամ էսքիզ։ Մենք հարցեր ենք տալիս։"),
         ("Ֆիքսված գին", "Գրավոր ստանում եք աշխատանքի ծավալը, գինը և ժամկետը։ Մեծ նախագծերը բաժանվում են փուլերի։"),
         ("Հավաքում և թեստեր", "Ընթացքը տեսնում եք լուսանկարներով, տեսանյութով կամ գրանցումներով, խնդիրների մասին իմանում եք անմիջապես։"),
         ("Հանձնում", "Ստանում եք կոդը, ֆայլերը, ուղեցույցը և ցուցակ՝ ինչն է ստուգված և ինչը՝ ոչ։")],
  q_h="Հաճախ տրվող հարցեր",
  faq=[("Ո՞վ է կանգնած Kayts Labs-ի հետևում", "Փոքր արհեստանոց Հայաստանում, որը ղեկավարում է ներդրված համակարգերի ինժեներ՝ 12 տարվա փորձով։ Լրիվ անունն ու տվյալները կստանաք մինչև ստորագրելն ու վճարելը։"),
       ("Ո՞ւմ է պատկանում արդյունքը", "Ձեզ։ Վճարումից հետո Ձեզ համար ստեղծված կոդն ու ֆայլերը Ձերն են։"),
       ("Կստորագրե՞ք NDA", "Այո, կարդալուց հետո։"),
       ("Ինչպե՞ս ենք շփվում", "Գրավոր՝ հայերեն, ռուսերեն կամ անգլերեն, որպեսզի պայմանավորվածությունները պահպանվեն։ Հայերեն կարող ենք նաև զանգով խոսել։"),
       ("Օգտագործո՞ւմ եք ԱԲ", "Այո, որպես գործիք՝ ավտոմատ հավաքման և թեստերի հետ միասին։ Եթե Ձեր նախագծում դա արգելված է, ասեք մինչև աշխատանքը սկսելը։"),
       ("Որտե՞ղ եք գտնվում", "Հայաստանում։ Ծրագրերն ու նախագծումը կատարում ենք հեռավար, նախատիպերն ուղարկում ենք սուրհանդակով։ Ձեր հարթակը կարող եք ուղարկել մեզ։"),
       ("Կարո՞ղ եք մի քանի հատ պատրաստել", "Այո, տպված դետալների և ձեռքով հավաքված սարքերի փոքր խմբաքանակներ։ Մեծ քանակի համար կստանաք արտադրության ֆայլեր։")],
  c_h="Պատմեք Ձեր սարքի մասին", c_t="Օգտակար է նշել՝ ինչ պետք է անի, ինչ հարթակ կամ դետալներ ունեք, քանի հատ և մինչև երբ։",
  mail="Գրել նամակ", up="Պատվիրել Upwork-ում", foot="Հայաստան, աշխատում ենք ամբողջ աշխարհի հետ", built="Պատրաստված է"),
}

PAGES = {
"esp32-firmware": dict(title="ESP32 and STM32 firmware development | Kayts Labs", h1="ESP32 and STM32 firmware",
  desc="Freelance ESP32 and STM32 firmware: sensors, displays, relays, Wi-Fi, MQTT, web dashboards and bug fixing. Arduino, PlatformIO, ESP-IDF and FreeRTOS.",
  lead="New firmware for your device, or a fix for the one that keeps restarting. Backed by 12 years of embedded systems work.", img=("growbox.webp", "Web dashboard of our grow box controller with sensor values and device switches"),
  cols=[("What we work on", ["Sensors, displays, relays and motors", "Wi-Fi, Bluetooth LE, MQTT and web dashboards", "SD card logging and updates over the air", "Crashes, resets and slow or unstable code"]),
        ("What you get", ["Complete project for PlatformIO, Arduino or ESP-IDF", "Wiring table and setup guide", "Automated tests where the code allows it", "Clear list of what was tested, and on which board"]),
        ("What to send us", ["Board name and connected parts", "What it should do", "Your code and serial log, for a bug", "Photo of the wiring, if there is one"])],
  note="We can test general code on an ESP32-S3 board here. Code for your own parts needs a final check on your hardware, and we guide you through it."),
"enclosure-design": dict(title="Enclosure design for PCBs and electronics | Kayts Labs", h1="Enclosures that fit your board",
  desc="Custom 3D-printable enclosures for PCBs, ESP32, Raspberry Pi and sensors. Fusion 360 design, STEP and STL files, printed test copies from our print farm.",
  lead="We design cases, brackets and mounts around your real board, and can print a test copy before you order more.", img=("enclosure.webp", "Exploded view of a two-part enclosure with a circuit board between lid and base"),
  cols=[("What we design", ["Cases for ESP32, Raspberry Pi and custom boards", "Wall, rail and pole mounts", "Openings for connectors, buttons and displays", "Vents, screw posts and cable outlets"]),
        ("What you get", ["STEP and STL files that are yours to keep", "Print settings and assembly guide", "Printed test copy, if you want one", "Changes after the first fit test, as agreed"]),
        ("What to send us", ["STEP file of the board, or a drawing with sizes", "Hole positions and height of tall parts", "Photos from every side", "Where the device will be used"])],
  note="Have only the physical board? Photos with a ruler or caliper measurements are a good start."),
"3d-printing": dict(title="3D printing, single parts and small batches | Kayts Labs", h1="3D printing, from one part to a small batch",
  desc="3D printing service in Armenia on six Bambu Lab printers: prototypes, functional parts and small batches up to about 25 x 25 cm. Design help included if you have no file.",
  lead="Prototypes, replacement parts and small batches on our print farm in Armenia, shipped to you. No 3D file yet? We can design the part for you.", img=("device.webp", "Exploded render of a robot body made of printable parts"),
  cols=[("The farm", ["Four Bambu Lab P2S", "Two Bambu Lab A1", "Parts up to about 25 × 25 cm", "PLA, PETG, ABS/ASA and TPU"]),
        ("Good for", ["Checking a design before a larger order", "Cases, brackets, holders and adapters", "Models for exhibitions and architects", "Several copies of the same part"]),
        ("What to send us", ["STL, STEP or 3MF file, or a sketch", "Number of copies and colour", "What the part must withstand", "City or country for delivery"])],
  note="Tell us about heat, sunlight, load and food contact before we start. They decide which material is suitable, or whether printing is the wrong choice."),
}

CSS = """
@font-face{font-family:Onest;src:url(/fonts/onest-latin.woff2);font-weight:400 800;font-display:swap;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212}
@font-face{font-family:Onest;src:url(/fonts/onest-cyrillic.woff2);font-weight:400 800;font-display:swap;unicode-range:U+0400-045F,U+0490-0491,U+2116}
@font-face{font-family:NotoArm;src:url(/fonts/noto-armenian.woff2);font-weight:400 800;font-display:swap;unicode-range:U+0530-058F,U+FB13-FB17}
:root{color-scheme:light;--ink:#14161c;--soft:#555b66;--ground:#e9ebee;--line:#d3d7dd;--go:#c2410c}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:84px;scroll-behavior:smooth}
body{margin:0;background:#fff;color:var(--ink);font:17px/1.6 Onest,NotoArm,system-ui,sans-serif;overflow-x:clip}
a{color:inherit;text-underline-offset:.22em;text-decoration-thickness:1px}img{display:block;max-width:100%}p,h1,h2,h3,ul,ol,dl,dd,figure{margin:0;padding:0}ul,ol{list-style:none}
h1,h2,h3{line-height:1.12;font-weight:600;text-wrap:balance;letter-spacing:-.015em}h1{font-size:clamp(34px,4.3vw,58px);letter-spacing:-.025em}h2{font-size:clamp(27px,2.8vw,38px)}h3{font-size:21px;letter-spacing:-.005em}
:lang(hy) h1{font-size:clamp(28px,3.3vw,44px);line-height:1.22}:lang(ru) h1{font-size:clamp(31px,3.8vw,52px)}:lang(hy) h1,:lang(hy) h2,:lang(hy) h3{letter-spacing:0}
.in{max-width:1200px;margin:auto}.band{padding:clamp(56px,7vw,104px) max(5vw,18px)}.soft{color:var(--soft)}
header{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);padding:0 max(5vw,18px)}
header .in{display:flex;align-items:center;gap:28px;min-height:68px}header a{text-decoration:none;font-size:15px}header a:hover{text-decoration:underline}
.me{margin-right:auto;line-height:1.3}.me{display:flex;align-items:center;gap:12px}.me img{width:36px;height:36px}.me b{display:block;font-size:17px;font-weight:600}.me span{color:var(--soft);font-size:14px}
.links,.lang{display:flex;gap:22px}.lang{gap:4px}.lang a{padding:12px 7px;color:var(--soft)}.lang [aria-current]{color:var(--ink);font-weight:600}
.btn{display:inline-flex;align-items:center;min-height:50px;padding:10px 24px;background:var(--go);color:#fff;text-decoration:none;font-weight:600;border-radius:4px}.btn:hover{background:#9a3412}
.btn.alt{background:none;color:inherit;box-shadow:inset 0 0 0 1px currentColor}.btn.alt:hover{background:#0000000d}.acts{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}
:focus-visible{outline:3px solid var(--go);outline-offset:3px}
.hero{background:var(--ground);padding:0 max(5vw,18px)}.hero .in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;align-items:center;padding:clamp(28px,3.5vw,52px) 0}
.hero .lead{font-size:19px;margin-top:22px;max-width:48ch}
.device{position:relative;width:min(100%,590px);margin-left:auto}.device img{width:70%;height:auto}
.device svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}.device li{position:absolute;left:78%;transform:translateY(-50%);font-size:15px;font-weight:600;line-height:1.25;width:24%}
.cap{font-size:14px;color:var(--soft);margin-top:14px;max-width:52ch}.device+.cap{margin-left:auto;width:min(100%,590px)}
.facts{background:var(--ink);color:#fff;padding:0 max(5vw,18px)}.facts dl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}.facts div div{padding:26px 0}
.facts dt{font-size:24px;font-weight:600}.facts dd{color:#c5cad3;font-size:15px;line-height:1.4;margin-top:4px}
.three,.four{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(24px,3.4vw,48px);margin-top:44px}.four{grid-template-columns:repeat(4,minmax(0,1fr))}
.three>*,.four>*{border-top:2px solid var(--ink);padding-top:20px;display:flex;flex-direction:column}.three p,.four p{margin-top:10px;color:var(--soft)}
.list{margin-top:18px}.list li{padding:9px 0;border-top:1px solid var(--line);font-size:16px}.three .go{margin-top:auto;padding:14px 0 0;font-weight:600}
.also{margin-top:36px}.work{background:#f6f7f8}.intro{margin-top:12px;color:var(--soft);max-width:62ch}
.case{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:clamp(24px,4vw,64px);align-items:center;padding:36px 0;border-top:1px solid var(--line)}.case:first-of-type{margin-top:40px}
.case .shot{aspect-ratio:16/10;overflow:hidden;border:1px solid var(--line);border-radius:4px;background:#fff}.case .shot img{width:100%;height:100%;object-fit:cover;object-position:top}.case .shot.fit img{object-fit:contain;object-position:center}
.case h3{font-size:25px}.case p{margin-top:12px;max-width:60ch}.case dl{margin-top:16px;font-size:15px;color:var(--soft)}.case .go{display:inline-block;margin-top:12px;padding:8px 0;font-weight:600}
.case dd{margin-top:6px}.case dd:first-of-type{color:var(--ink);font-weight:600}
.faq{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 clamp(28px,5vw,72px);margin-top:36px}.faq div{border-top:1px solid var(--line);padding:22px 0}.faq dt{font-weight:600;font-size:18px}.faq dd{margin-top:6px;color:var(--soft)}
.contact{background:var(--ink);color:#fff}.contact p{margin-top:16px;font-size:19px;max-width:58ch;color:#d5d9e0}.contact .btn.alt:hover{background:#ffffff14}.contact .addr{font-size:17px;margin-top:22px;overflow-wrap:anywhere}
footer{background:var(--ink);color:#c5cad3;padding:0 max(5vw,18px)}footer .in{display:flex;flex-wrap:wrap;gap:8px 28px;font-size:15px;border-top:1px solid #3a3f4a;padding:24px 0}footer p{margin-right:auto}footer a{padding:4px 0}
.page{background:var(--ground);padding:0 max(5vw,18px)}.page .in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,80px);align-items:center;padding:clamp(36px,5vw,72px) 0}.page p{font-size:19px;margin-top:20px}
.page .pic{background:#fff;border:1px solid var(--line);border-radius:4px;overflow:hidden}.page .pic img{width:100%}.page .pic.bare{background:none;border:0}.page .pic.bare img{width:auto;max-height:480px;margin:auto}
@media(max-width:1020px){.links{display:none}.four{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:820px){.hero .in,.page .in,.case,.faq,.three{grid-template-columns:minmax(0,1fr)}.facts dl{grid-template-columns:repeat(2,minmax(0,1fr));gap:0 20px}.facts div div{padding:16px 0}.device{margin:18px 0 0}.device+.cap{margin-left:0}.case{gap:18px}}
@media(max-width:560px){.me span{display:none}header .in{gap:10px}.lang a{padding:12px 5px;font-size:14px}.four{grid-template-columns:minmax(0,1fr)}.device li{font-size:13px}.btn{flex:1 1 auto;justify-content:center}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

e = html.escape


def head(lang, title, desc, path, alternates, ld):
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{HOME[l]}">' for l in HOME) + \
        f'<link rel="alternate" hreflang="x-default" href="{SITE}/">' if alternates else ""
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{e(title)}</title>'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(desc)}">'
            f'<link rel="canonical" href="{SITE}{path}">{alt}<meta property="og:title" content="{e(title)}">'
            f'<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{SITE}{path}"><meta property="og:type" content="website">'
            f'<meta property="og:image" content="{SITE}/img/share.jpg"><meta name="twitter:card" content="summary_large_image">'
            f'<link rel="icon" href="/img/icon.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css">'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>')


SHORT = {"en": "EN", "ru": "RU", "hy": "ՀԱՅ"}


def bar(t, lang):
    home = HOME[lang]
    nav = "".join(f'<a href="{home}#{i}">{e(n)}</a>' for i, n in zip(["services", "projects", "process", "contact"], t["nav"]))
    langs = "".join(f'<a href="{HOME[l]}" lang="{l}" hreflang="{l}" title="{n}" aria-label="{n}"{" aria-current=true" if l == lang else ""}>{SHORT[l]}</a>' for l, n in NAMES.items())
    return (f'<header><div class="in"><a class="me" href="{home}"><img src="/img/icon.svg" alt="" width="36" height="36"><div><b>{e(t["name"])}</b><span>{e(t["role"])}</span></div></a>'
            f'<nav class="links">{nav}</nav><div class="lang">{langs}</div></div></header>')


def mailto():
    return f"mailto:{EMAIL}?subject=Project%20request"


def contact(t):
    return (f'<section class="band contact" id="contact"><div class="in"><h2>{e(t["c_h"])}</h2><p>{e(t["c_t"])}</p>'
            f'<div class="acts"><a class="btn" href="{mailto()}">{e(t["mail"])}</a><a class="btn alt" href="{UPWORK}">{e(t["up"])}</a></div>'
            f'<p class="addr">{EMAIL}</p></div></section>'
            f'<footer><div class="in"><p>{e(t["name"])}. {e(t["foot"])}</p><a href="{GITHUB}">GitHub</a><a href="{CULTS}">Cults3D</a><a href="{UPWORK}">Upwork</a>'
            f'<span>{e(t["built"])} <a href="https://claude.com/claude-code">Claude</a></span></div></footer></body></html>\n')


def bullets(xs):
    return '<ul class="list">' + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul>"


def device(t):
    """The exploded render with labels. Coordinates are in picture pixels: 580 x 800, shown at 70 % of the width."""
    marks = [((290, 112), 16), ((372, 432), 432), ((466, 560), 560), ((284, 700), 700)]
    lines = "".join(f'<path d="M{x} {y}V{to}H630"/><circle cx="{x}" cy="{y}" r="4.5"/>' for (x, y), to in marks)
    names = "".join(f'<li style="top:{to / 8:.2f}%">{e(n)}</li>' for n, (_, to) in zip(t["parts"], marks))
    return (f'<div><div class="device"><img src="/img/device.webp" alt="{e(t["hero_alt"])}" width="1160" height="1600">'
            f'<svg viewBox="0 0 828.6 800" aria-hidden="true"><g fill="none" stroke="#14161c" stroke-width="1.5">{lines.replace("<circle", "<circle fill=#c2410c stroke=none").replace("=#c2410c", "=\'#c2410c\'").replace("=none", "=\'none\'")}</g></svg><ul>{names}</ul></div>'
            f'<p class="cap">{e(t["hero_cap"])}</p></div>')


def home(lang):
    t = T[lang]
    ld = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": t["name"], "description": t["desc"], "url": SITE + HOME[lang],
          "image": SITE + "/img/share.jpg", "email": EMAIL, "areaServed": "Worldwide", "address": {"@type": "PostalAddress", "addressCountry": "AM"}, "knowsLanguage": ["en", "ru", "hy"],
          "sameAs": [GITHUB, CULTS, UPWORK], "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": x[0], "description": x[1]}} for x in t["services"]]}
    services = "".join(f'<div><h3>{e(n)}</h3><p>{e(d)}</p>{bullets(xs)}' + (f'<a class="go" href="{u}" aria-label="{e(t["more"])}: {e(n)}">{e(t["more"])}</a>' if u else "") + "</div>" for n, d, xs, u in t["services"])
    facts = "".join(f"<div><div><dt>{e(a)}</dt><dd>{e(b)}</dd></div></div>" for a, b in t["facts"])
    work = "".join(f'<article class="case"><a class="shot{" fit" if "encl" in i else ""}" href="{GITHUB}/{r}" tabindex="-1" aria-hidden="true"><img src="/img/{i}" alt="" loading="lazy"></a>'
                   f'<div><h3>{e(n)}</h3><p>{e(d)}</p><dl><dd>{e(stack)}</dd><dd>{e(state)}</dd></dl><a class="go" href="{GITHUB}/{r}" aria-label="{e(t["code"])}: {e(n)}">{e(t["code"])}</a></div></article>'
                   for n, d, stack, state, i, r in t["projects"])
    steps = "".join(f"<li><h3>{e(n)}</h3><p>{e(d)}</p></li>" for n, d in t["steps"])
    faq = "".join(f"<div><dt>{e(q)}</dt><dd>{e(a)}</dd></div>" for q, a in t["faq"])
    prints = "/3d-printing/" if lang == "en" else mailto()
    return (head(lang, t["title"], t["desc"], HOME[lang], True, ld) + bar(t, lang) +
            f'<main><section class="hero"><div class="in"><div><h1>{e(t["h1"])}</h1><p class="lead">{e(t["lead"])}</p>'
            f'<div class="acts"><a class="btn" href="#contact">{e(t["cta"])}</a><a class="btn alt" href="#projects">{e(t["see"])}</a></div></div>{device(t)}</div></section>'
            f'<section class="facts"><div class="in"><dl>{facts}</dl></div></section>'
            f'<section class="band" id="services"><div class="in"><h2>{e(t["s_h"])}</h2><div class="three">{services}</div><p class="also">{e(t["print_t"])} <a href="{prints}">{e(t["print_l"])}</a></p></div></section>'
            f'<section class="band work" id="projects"><div class="in"><h2>{e(t["w_h"])}</h2><p class="intro">{e(t["w_t"])}</p>{work}<p><a href="{CULTS}">{e(t["models"])}</a></p></div></section>'
            f'<section class="band" id="process"><div class="in"><h2>{e(t["h_h"])}</h2><ol class="four">{steps}</ol></div></section>'
            f'<section class="band work"><div class="in"><h2>{e(t["q_h"])}</h2><dl class="faq">{faq}</dl></div></section></main>' + contact(t))


def service(slug):
    p, t = PAGES[slug], T["en"]
    ld = {"@context": "https://schema.org", "@type": "Service", "name": p["h1"], "description": p["desc"], "url": f"{SITE}/{slug}/", "areaServed": "Worldwide",
          "provider": {"@type": "Organization", "name": t["name"], "url": SITE + "/"}}
    cols = "".join(f'<div><h2 style="font-size:22px">{e(h)}</h2>{bullets(xs)}</div>' for h, xs in p["cols"])
    return (head("en", p["title"], p["desc"], f"/{slug}/", False, ld) + bar(t, "en") +
            f'<main><section class="page"><div class="in"><div><h1>{e(p["h1"])}</h1><p>{e(p["lead"])}</p><div class="acts"><a class="btn" href="#contact">{e(t["cta"])}</a></div></div>'
            f'<div class="pic{" bare" if "device" in p["img"][0] else ""}"><img src="/img/{p["img"][0]}" alt="{e(p["img"][1])}"></div></div></section>'
            f'<section class="band"><div class="in"><div class="three" style="margin-top:0">{cols}</div><p class="also soft">{e(p["note"])}</p></div></section></main>' + contact(t))


def write(path, text):
    f = ROOT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    write("style.css", CSS.strip() + "\n")
    write("img/icon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="5" fill="#14161c"/><path d="M16 4c1 8 4 11 12 12-8 1-11 4-12 12-1-8-4-11-12-12 8-1 11-4 12-12z" fill="#f97316"/></svg>\n')
    for lang in T:
        write(HOME[lang].strip("/") + "/index.html" if lang != "en" else "index.html", home(lang))
    for slug in PAGES:
        write(f"{slug}/index.html", service(slug))
    urls = [HOME[l] for l in T] + [f"/{s}/" for s in PAGES]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
          "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    write("404.html", head("en", "Page not found", "Page not found", "/", False, {}) + bar(T["en"], "en") +
          '<main class="band"><div class="in"><h1>Page not found</h1><p style="margin-top:20px"><a href="/">Go to the start page</a></p></div></main></body></html>\n')
    write(".nojekyll", "")
    print("built", len(urls), "pages")
