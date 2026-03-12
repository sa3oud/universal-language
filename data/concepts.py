# 15 universal concepts expressed naturally in 6 languages
# Each tuple: (english, french, arabic, japanese, chinese, swahili)

concepts = {
    "love": (
        "Love is a deep feeling of affection and care for another.",
        "L'amour est un sentiment profond d'affection et de soin pour autrui.",
        "الحب هو شعور عميق بالمودة والاهتمام بالآخرين.",
        "愛は他者への深い愛情と思いやりの感情です。",
        "爱是对他人深深的感情和关怀。",
        "Upendo ni hisia ya kina ya upole na utunzaji kwa mwingine."
    ),
    "freedom": (
        "Freedom is the power to act and speak without restraint.",
        "La liberté est le pouvoir d'agir et de parler sans contrainte.",
        "الحرية هي القدرة على التصرف والكلام دون قيود.",
        "自由とは、制約なく行動し話す力です。",
        "自由是不受约束地行动和说话的权力。",
        "Uhuru ni uwezo wa kutenda na kusema bila kizuizi."
    ),
    "justice": (
        "Justice means giving everyone what they fairly deserve.",
        "La justice signifie donner à chacun ce qu'il mérite équitablement.",
        "العدالة تعني إعطاء كل شخص ما يستحقه بشكل عادل.",
        "正義とは、すべての人に公平に値するものを与えることです。",
        "正义意味着给予每个人他们应得的东西。",
        "Haki inamaanisha kuwapa watu wote wanachostahili."
    ),
    "home": (
        "Home is the place where you feel safe, loved and at peace.",
        "La maison est l'endroit où l'on se sent en sécurité, aimé et en paix.",
        "المنزل هو المكان الذي تشعر فيه بالأمان والحب والسلام.",
        "家とは、安全で愛され、平和を感じる場所です。",
        "家是你感到安全、被爱和平静的地方。",
        "Nyumba ni mahali ambapo unahisi salama, upendwa na amani."
    ),
    "war": (
        "War brings destruction, suffering and loss to all people.",
        "La guerre apporte destruction, souffrance et perte à tous.",
        "الحرب تجلب الدمار والمعاناة والخسارة للجميع.",
        "戦争はすべての人に破壊、苦しみ、喪失をもたらします。",
        "战争给所有人带来破坏、苦难和损失。",
        "Vita huleta uharibifu, mateso na hasara kwa watu wote."
    ),
    "fear": (
        "Fear is an emotion triggered by perceived danger or threat.",
        "La peur est une émotion déclenchée par un danger ou une menace perçue.",
        "الخوف هو عاطفة تنشأ عن خطر أو تهديد محسوس.",
        "恐怖は、感知された危険や脅威によって引き起こされる感情です。",
        "恐惧是由感知到的危险或威胁触发的情绪。",
        "Hofu ni hisia inayosababishwa na hatari au tishio linaloonekana."
    ),
    "hope": (
        "Hope is the belief that good things will happen in the future.",
        "L'espoir est la conviction que de bonnes choses arriveront à l'avenir.",
        "الأمل هو الاعتقاد بأن أشياء جيدة ستحدث في المستقبل.",
        "希望とは、将来良いことが起こるという信念です。",
        "希望是相信未来会有好事发生的信念。",
        "Tumaini ni imani kwamba mambo mazuri yatatokea siku zijazo."
    ),
    "truth": (
        "Truth is what accurately reflects reality and facts.",
        "La vérité est ce qui reflète fidèlement la réalité et les faits.",
        "الحقيقة هي ما يعكس الواقع والحقائق بدقة.",
        "真実とは、現実と事実を正確に反映するものです。",
        "真相是准确反映现实和事实的东西。",
        "Ukweli ni kile kinachoakisi hali halisi na ukweli kwa usahihi."
    ),
    "power": (
        "Power is the ability to influence and control others or events.",
        "Le pouvoir est la capacité d'influencer et de contrôler les autres ou les événements.",
        "القوة هي القدرة على التأثير والسيطرة على الآخرين أو الأحداث.",
        "権力とは、他者や出来事に影響を与え、制御する能力です。",
        "权力是影响和控制他人或事件的能力。",
        "Nguvu ni uwezo wa kuathiri na kudhibiti wengine au matukio."
    ),
    "family": (
        "Family is the group of people bound by love, blood or choice.",
        "La famille est le groupe de personnes liées par l'amour, le sang ou le choix.",
        "الأسرة هي مجموعة الأشخاص المرتبطين بالحب أو الدم أو الاختيار.",
        "家族とは、愛、血縁、または選択によって結ばれた人々のグループです。",
        "家庭是由爱、血缘或选择联系在一起的一群人。",
        "Familia ni kundi la watu waliounganishwa na upendo, damu au chaguo."
    ),
    "death": (
        "Death is the end of life, a universal experience shared by all.",
        "La mort est la fin de la vie, une expérience universelle partagée par tous.",
        "الموت هو نهاية الحياة، تجربة عالمية يشاركها الجميع.",
        "死は生命の終わりであり、すべての人が共有する普遍的な経験です。",
        "死亡是生命的终结，是所有人共同经历的普遍体验。",
        "Kifo ni mwisho wa maisha, uzoefu wa ulimwengu wote unaoshirikiwa na wote."
    ),
    "beauty": (
        "Beauty is the quality that brings pleasure to the senses and mind.",
        "La beauté est la qualité qui apporte du plaisir aux sens et à l'esprit.",
        "الجمال هو الصفة التي تجلب السرور للحواس والعقل.",
        "美しさとは、感覚と心に喜びをもたらす質です。",
        "美是给感官和心灵带来愉悦的品质。",
        "Uzuri ni sifa inayoleta furaha kwa hisi na akili."
    ),
    "time": (
        "Time is the continuous progression of existence and events.",
        "Le temps est la progression continue de l'existence et des événements.",
        "الزمن هو التقدم المستمر للوجود والأحداث.",
        "時間とは、存在と出来事の継続的な進行です。",
        "时间是存在和事件的连续进程。",
        "Wakati ni mwenendo unaoendelea wa uwepo na matukio."
    ),
    "god": (
        "God is the supreme being worshipped as creator of the universe.",
        "Dieu est l'être suprême vénéré comme créateur de l'univers.",
        "الله هو الكائن الأسمى الذي يُعبد باعتباره خالق الكون.",
        "神とは、宇宙の創造者として崇拝される最高の存在です。",
        "神是被崇拜为宇宙创造者的最高存在。",
        "Mungu ni kiumbe cha juu kinachoadhimishwa kama muumba wa ulimwengu."
    ),
    "money": (
        "Money is the medium used to exchange goods and measure value.",
        "L'argent est le moyen utilisé pour échanger des biens et mesurer la valeur.",
        "المال هو الوسيلة المستخدمة لتبادل السلع وقياس القيمة.",
        "お金とは、商品を交換し価値を測るために使われる媒介です。",
        "金钱是用来交换商品和衡量价值的媒介。",
        "Pesa ni njia inayotumiwa kubadilishana bidhaa na kupima thamani."
    ),
}

languages = ["English", "French", "Arabic", "Japanese", "Chinese", "Swahili"]

# Special case: Saad — semantic drift within Arabic itself
concepts["saad"] = (
    "Saad means a deep lasting happiness and inner fulfilment.",
    "Saad désigne un bonheur profond et durable, une félicité intérieure.",
    "سعد يعني السعادة العميقة والرضا الداخلي الدائم.",
    "サアドとは、深く lasting な幸福と内なる充足感を意味します。",
    "萨阿德意味着深刻持久的幸福和内心的满足感。",
    "Saad inamaanisha furaha ya kina ya kudumu na utimilifu wa ndani."
)

# Also add Moroccan Darija interpretation as a 7th note
saad_darija_note = "In Moroccan Darija: Saad = Fortune, Chance, Lucky star — not happiness"

# Saad in Moroccan Darija — fortune/luck meaning
concepts["saad_darija"] = (
    "Fortuna, luck, a lucky star shining upon someone's destiny",
    "Fortuna, chance, une étoile chanceuse qui brille sur le destin de quelqu'un",
    "سعد هو الحظ والنجمة المحظوظة التي تضيء على مصير شخص ما في الدارجة المغربية",
    "フォルトゥナ、幸運、誰かの運命を照らす幸運の星",
    "命运之星，照耀某人命运的幸运星",
    "Fortuna, bahati, nyota ya bahati inayoangaza hatima ya mtu"
)

# Saad in Classical Arabic — pure happiness meaning  
concepts["saad_classical"] = (
    "A profound inner happiness, felicity and spiritual contentment",
    "Un bonheur intérieur profond, une félicité et un contentement spirituel",
    "سعد هو السعادة الداخلية العميقة والبهجة والرضا الروحي",
    "深い内なる幸福、至福、精神的な満足感",
    "深刻的内心幸福、幸福和精神满足",
    "Furaha ya ndani ya kina, neema na utulivu wa kiroho"
)

# Saad as a name — neutral, identity meaning
concepts["saad_name"] = (
    "Saad is a male given name meaning blessed and fortunate",
    "Saad est un prénom masculin signifiant béni et chanceux",
    "سعد اسم علم مذكر يعني المبارك والمحظوظ",
    "サアドは祝福され幸運であることを意味する男性の名前です",
    "萨阿德是一个男性名字，意思是有福气和幸运的",
    "Saad ni jina la kiume lenye maana ya kubarikiwa na kuwa na bahati"
)
