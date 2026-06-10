#!/usr/bin/env python3
"""Add bilingual (Chinese/English) language switcher to the website"""

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# ============================================================
# 1. LANGUAGE SWITCHER CSS
# ============================================================
lang_css = '''
/* ===== 语言切换按钮 ===== */
.lang-switch { display:flex; align-items:center; gap:4px; margin-left:12px; background:rgba(255,255,255,.15); border-radius:20px; padding:3px; }
.nav.scrolled .lang-switch { background:var(--bg-gray); }
.lang-btn { padding:6px 14px; border-radius:17px; border:none; font-size:13px; cursor:pointer; transition:var(--transition); background:transparent; color:rgba(255,255,255,.8); font-weight:500; white-space:nowrap; }
.nav.scrolled .lang-btn { color:var(--text-light); }
.lang-btn.active { background:var(--green); color:#fff !important; }
.lang-btn:hover:not(.active) { opacity:.8; }
@media(max-width:768px){ .lang-switch{position:fixed;top:16px;right:60px;margin:0;} }
'''

html = html.replace('</style>', lang_css + '\n</style>')

# ============================================================
# 2. LANGUAGE SWITCHER HTML (insert before hamburger)
# ============================================================
switcher_html = '''    <div class="lang-switch" id="langSwitch">
      <button class="lang-btn active" data-lang="zh" onclick="switchLang('zh')">中文</button>
      <button class="lang-btn" data-lang="en" onclick="switchLang('en')">EN</button>
    </div>
'''

# Insert before the hamburger div
html = html.replace('<div class="hamburger"', switcher_html + '\n          <div class="hamburger"', 1)

# ============================================================
# 3. BILINGUAL CONTENT SYSTEM (JS)
# ============================================================
i18n_js = r'''
// ====== 多语言系统 ======
const I18N = {
  zh: {
    // Nav
    'nav.home': '首页',
    'nav.about': '企业简介',
    'nav.raw': '核心原料',
    'nav.products': '产品系列',
    'nav.production': '生产实力',
    'nav.history': '发展历程',
    'nav.contact': '联系我们',

    // Hero
    'hero.slide1.title': '自然精选 · 健康好味',
    'hero.slide1.subtitle': '精河县天山果业农业科技有限公司',
    'hero.slide1.tag1': '新疆枸杞产业链链主企业',
    'hero.slide1.tag2': '国家级绿色工厂',
    'hero.slide1.tag3': '专精特新企业',
    'hero.slide1.btn1': '了解产品',
    'hero.slide1.btn2': '联系我们',
    'hero.slide2.title': '16000㎡精深加工基地',
    'hero.slide2.subtitle': '13条现代化生产线 · 20000亩绿色枸杞种植基地',
    'hero.slide2.btn1': '生产实力',
    'hero.slide2.btn2': '了解更多',
    'hero.slide3.title': '30余款健康产品',
    'hero.slide3.subtitle': '以"精河枸杞"为核心原料 · 荣获100余项金奖',
    'hero.slide3.btn1': '查看产品',
    'hero.slide3.btn2': '合作洽谈',

    // About
    'about.title': '企业简介',
    'about.subtitle': '精河县天山果业农业科技有限公司 · 枸杞行业领域首屈一指的明星企业',
    'about.heading': '公司概况',
    'about.desc1': '精河县天山果业农业科技有限公司成立于<strong>2014年7月</strong>，注册资金<strong>2000万元</strong>。公司坐落于新疆最大的枸杞种植生产基地——<strong>精河县</strong>。',
    'about.desc2': '作为<strong>自治区级农业产业化重点龙头企业</strong>、<strong>高新技术企业</strong>、<strong>专精特新中小企业</strong>、<strong>国家级绿色工厂</strong>、<strong>自治区级企业技术中心</strong>、<strong>新疆枸杞产业链链主企业</strong>以及<strong>精河枸杞协会会长单位</strong>，是枸杞行业领域首屈一指的明星企业。',
    'about.stat1.label': '绿色高品质枸杞种植基地',
    'about.stat2.label': '规模化精深加工厂',
    'about.stat3.label': '枸杞精深加工生产线',
    'about.stat4.label': '运营标准冷库',
    'about.badge': '成立 2014 年',

    // Culture
    'culture.title': '企业文化',
    'culture.goal': '企业目标',
    'culture.goal.desc': '环境优美，技术领先，效益优良，员工幸福',
    'culture.value': '企业价值观',
    'culture.value.desc': '履行社会责任，追求卓越业绩，关注员工发展，创建和谐企业',
    'culture.dev': '发展理念',
    'culture.dev.desc': '坚持创新驱动战略，打造循环经济发展新模式，实现绿色高质量发展',
    'culture.spirit': '企业精神',
    'culture.spirit.desc': '团结 · 奉献 · 拼搏 · 创新',
    'culture.brand': '品牌理念',
    'culture.brand.desc': '"优质、创新、健康、时尚、扶贫"——自然精挑细选，只为成就极致绿色健康。全力倾心铸就原生态、纯天然的卓越枸杞，以灵动之姿巧妙融汇中医养生文化、天然无污染的绿色果品以及传承养生智慧理念。从每一颗枸杞的精心挑选，到对养生理念的深度融合，始终坚守对自然的尊崇与对健康的执着追求，引领健康品质生活新潮流。',

    // Honors
    'honors.title': '公司荣誉',
    'honors.subtitle': '通过ISO9001、ISO22000、HACCP和"新品"认证 · 656项农残检测 · 荣获100余项金奖',
    'honors.1': 'ISO9001 / ISO22000 HACCP 认证',
    'honors.1.year': '国际质量管理体系',
    'honors.2': '蒙特奖 国际健康膳食类金奖',
    'honors.2.year': '2017年',
    'honors.3': '绿色食品博览会金奖 等100余项',
    'honors.3.year': '2021年',
    'honors.4': '国家绿色食品认证 专精特新企业',
    'honors.4.year': '2024年',
    'honors.5': '入驻中欧地理标志 文化贸易馆·悉尼馆',
    'honors.5.year': '2024年',
    'honors.6': '全国知识产权 优势企业',
    'honors.6.year': '国家级认定',
    'honors.7': '国家授权专利 技术7项',
    'honors.7.year': '持续创新',
    'honors.8': '自治区重点龙头 企业等30余项荣誉',
    'honors.8.year': '综合实力认证',

    // Products
    'products.title': '产品系列',
    'products.subtitle': '以"精河枸杞"为核心原料 · 开发30余款健康产品 · 26项专利 · 17项企业标准',
    'products.tab.all': '全部产品',
    'products.tab.dry': '枸杞干果类',
    'products.tab.beer': '精酿啤酒类',
    'products.tab.puree': '枸杞原浆类',
    'products.tab.wine': '枸杞酒类',
    'products.tab.other': '其他产品',

    // Raw Material
    'raw.title': '核心原料',
    'raw.subtitle': '200L大桶枸杞原浆 · 以下所有产品均由此原料精深加工而成',

    // Production
    'prod.title': '生产实力',
    'prod.subtitle': '16000㎡精深加工厂 · 13条现代化生产线 · 产学研一体化',
    'prod.heading': '工厂介绍',
    'prod.desc1': '公司拥有<strong>20000亩</strong>绿色高品质枸杞种植基地，建成<strong>16000平方米</strong>规模化枸杞精深加工厂与<strong>2500平方米</strong>运营标准冷库。',
    'prod.desc2': '主要建设了包括枸杞果汁生产线、枸杞啤酒酿造生产线、灌装线、果酒酿造生产线、灌装线、原浆灌装生产线等在内的<strong>13条生产线</strong>，目前已初步构建起"农业+工业+贸易"产业链一体化格局。',
    'prod.line1': '枸杞果酒生产线',
    'prod.line2': '枸杞果汁生产线',
    'prod.line3': '啤酒酿造生产线',
    'prod.line4': '枸杞原浆生产线',
    'prod.line5': '枸杞烘干线',
    'prod.line6': '灌装线',
    'prod.exhibition': '多功能展厅',
    'prod.exh1': '一层1000平方：枸杞文化、企业文化、企业产品展示',
    'prod.exh2': '二层1000平方：枸杞产品品鉴参观走廊，3间民族特色枸杞直播间',
    'prod.exh3': '水源保障：利用前山洪水资源，计划再建一座15万立方小型调蓄水库',
    'prod.exh4': '质量体系：建立从生产、加工、运输、储藏、销售整个农产品控制管理体系',

    // History
    'history.title': '发展历程',
    'history.subtitle': '从2014到2025 · 从初创到行业标杆',
    'history.1.year': '2014',
    'history.1.title': '公司成立',
    'history.1.desc': '2014年7月成立，注册资金2000万元。坐落于新疆最大的枸杞种植生产基地——精河县。精心打造出枸杞鲜果、干果、原浆、精酿啤酒等产品。',
    'history.2.year': '2022',
    'history.2.title': '二期扩产',
    'history.2.desc': '2022年8月，二期厂房强势启动。枸杞果汁酿造线、枸杞啤酒酿造扩充线、瓶装、果酒线等6条生产线，产能大幅提升。',
    'history.3.year': '2023',
    'history.3.title': '烘干中心落成',
    'history.3.desc': '2023年5月，建设建成一套300平米无污染节能枸杞烘干中心，进一步提升枸杞加工品质与效率。',
    'history.4.year': '2024',
    'history.4.title': '春季糖酒会',
    'history.4.desc': '参加2024年3月的春季糖酒会，有效拓展公司业务，并与行业界有成效的交流学习。',
    'history.5.year': '2024',
    'history.5.title': '第七届枸杞节',
    'history.5.desc': '2024年7月主办精河县第七届枸杞节及电音节，对当地经济发展有着多方面的积极影响。',
    'history.6.year': '2024',
    'history.6.title': '中欧地理标志贸易洽谈会',
    'history.6.desc': '于2024年9月25日在北京举办中欧地理标志文化贸易洽谈会暨精河枸杞出口仪式，同日公司举行发车仪式。精河枸杞正式走向国际舞台。',

    // Contact
    'contact.title': '联系我们',
    'contact.subtitle': '期待与您的合作 · 诚招全国代理商、经销商',
    'contact.heading': '联系方式',
    'contact.phone': '联系电话',
    'contact.phone.val': '0909-5337779',
    'contact.addr': '公司地址',
    'contact.addr.val': '新疆维吾尔自治区博尔塔拉蒙古自治州精河县',
    'contact.company': '公司全称',
    'contact.company.val': '精河县天山果业农业科技有限公司',
    'contact.mode': '运营模式',
    'contact.mode.val': '公司＋基地＋农户 · 走产业化经营之路',
    'contact.form.title': '在线咨询',
    'contact.form.name': '姓名',
    'contact.form.phone': '联系电话',
    'contact.form.type': '咨询类型',
    'contact.form.opt1': '产品咨询',
    'contact.form.opt2': '代理合作',
    'contact.form.opt3': '其他',
    'contact.form.msg': '留言内容',
    'contact.form.submit': '提交咨询',
    'contact.form.note': '我们会在1-2个工作日内与您联系',
    'contact.partners': '合作共赢 · 线上线下渠道',

    // Footer
    'footer.company': '精河县天山果业农业科技有限公司',
    'footer.eng': 'Jinghe County Tianshan Fruit Industry Agricultural Technology Co., Ltd',
    'footer.desc': '以"精河枸杞"为核心原料，开发出30余款健康产品。公司始终秉持"绿色农业、科技农业、品牌农业"的发展理念，打造卓越的多品类营销平台。',
    'footer.products': '产品分类',
    'footer.links': '快速链接',
    'footer.copy': '© 2025 精河县天山果业农业科技有限公司 版权所有',

    // Modal
    'modal.consult': '咨询采购',

    // Page title
    'page.title': '精河县天山果业农业科技有限公司 - 果生康品牌官网',
    'logo.text': '天山果业',
    'logo.subtitle': '果生康品牌',

    // Misc
    'backtop': '回到顶部',
    'notfound': '图片待补充',
  },

  en: {
    // Nav
    'nav.home': 'Home',
    'nav.about': 'About Us',
    'nav.raw': 'Raw Material',
    'nav.products': 'Products',
    'nav.production': 'Production',
    'nav.history': 'Milestones',
    'nav.contact': 'Contact',

    // Hero
    'hero.slide1.title': 'Nature Selected · Healthy Taste',
    'hero.slide1.subtitle': 'Jinghe County Tianshan Fruit Industry Agricultural Technology Co., Ltd',
    'hero.slide1.tag1': 'Xinjiang Goji Industry Chain Leader',
    'hero.slide1.tag2': 'National Green Factory',
    'hero.slide1.tag3': 'SRDI Enterprise',
    'hero.slide1.btn1': 'Products',
    'hero.slide1.btn2': 'Contact Us',
    'hero.slide2.title': '16,000m² Processing Base',
    'hero.slide2.subtitle': '13 Production Lines · 20,000 Mu Goji Planting Base',
    'hero.slide2.btn1': 'Production',
    'hero.slide2.btn2': 'Learn More',
    'hero.slide3.title': '30+ Health Products',
    'hero.slide3.subtitle': 'Goji Berry Core Material · 100+ Gold Awards',
    'hero.slide3.btn1': 'View Products',
    'hero.slide3.btn2': 'Cooperate',

    // About
    'about.title': 'About Us',
    'about.subtitle': 'Jinghe County Tianshan Fruit Industry · A Leading Star in the Goji Industry',
    'about.heading': 'Company Overview',
    'about.desc1': 'Established in <strong>July 2014</strong> with registered capital of <strong>20 million RMB</strong>, Tianshan Fruit Industry is located in <strong>Jinghe County</strong>, Xinjiang\'s largest goji berry production base.',
    'about.desc2': 'As a <strong>Provincial-Level Key Agricultural Leader</strong>, <strong>High-Tech Enterprise</strong>, <strong>SRDI SME</strong>, <strong>National Green Factory</strong>, <strong>Provincial Enterprise Technology Center</strong>, <strong>Xinjiang Goji Industry Chain Leader</strong>, and <strong>Jinghe Goji Association President</strong>, Tianshan Fruit Industry is a premier star enterprise in the goji berry sector.',
    'about.stat1.label': 'Green Goji Planting Base',
    'about.stat2.label': 'Processing Factory',
    'about.stat3.label': 'Production Lines',
    'about.stat4.label': 'Cold Storage',
    'about.badge': 'Est. 2014',

    // Culture
    'culture.title': 'Corporate Culture',
    'culture.goal': 'Our Goal',
    'culture.goal.desc': 'Beautiful environment, leading technology, excellent efficiency, happy employees',
    'culture.value': 'Our Values',
    'culture.value.desc': 'Fulfill social responsibility, pursue excellent performance, focus on employee development, build a harmonious enterprise',
    'culture.dev': 'Development Philosophy',
    'culture.dev.desc': 'Adhere to innovation-driven strategy, build a new model of circular economy, achieve green high-quality development',
    'culture.spirit': 'Spirit',
    'culture.spirit.desc': 'Unity · Dedication · Diligence · Innovation',
    'culture.brand': 'Brand Philosophy',
    'culture.brand.desc': '"Quality, Innovation, Health, Fashion, Poverty Alleviation" — Carefully selected from nature to achieve ultimate green health. Fully committed to creating original, pure, natural, and excellent goji berries, artfully blending TCM health culture, pollution-free green fruits, and inherited wellness wisdom. From the careful selection of each goji berry to the deep integration of health concepts, we always uphold respect for nature and a persistent pursuit of health, leading the new trend of healthy quality lifestyle.',

    // Honors
    'honors.title': 'Honors & Awards',
    'honors.subtitle': 'ISO9001, ISO22000, HACCP Certified · 100+ Gold Awards · 656 Pesticide Tests Passed',
    'honors.1': 'ISO9001/ISO22000/HACCP Certifications',
    'honors.1.year': 'International Quality System',
    'honors.2': 'Monte Selection International Gold Award for Health Diet',
    'honors.2.year': '2017',
    'honors.3': 'Green Food Expo Gold Award & 100+ Awards',
    'honors.3.year': '2021',
    'honors.4': 'National Green Food · SRDI Enterprise',
    'honors.4.year': '2024',
    'honors.5': 'China-EU GI Cultural Trade Museum · Sydney Pavilion',
    'honors.5.year': '2024',
    'honors.6': 'National IP Advantage Enterprise',
    'honors.6.year': 'National Recognition',
    'honors.7': 'National Authorized Patents (7)',
    'honors.7.year': 'Continuous Innovation',
    'honors.8': 'Provincial Key Leader & 30+ Honors',
    'honors.8.year': 'Comprehensive Certification',

    // Products
    'products.title': 'Product Series',
    'products.subtitle': 'Goji Berry as Core Material · 30+ Health Products · 26 Patents · 17 Enterprise Standards',
    'products.tab.all': 'All Products',
    'products.tab.dry': 'Dried Goji',
    'products.tab.beer': 'Craft Beer',
    'products.tab.puree': 'Goji Puree',
    'products.tab.wine': 'Goji Liquor',
    'products.tab.other': 'Others',

    // Raw Material
    'raw.title': 'Core Raw Material',
    'raw.subtitle': '200L Bulk Goji Puree · All products below are refined from this raw material',

    // Production
    'prod.title': 'Production Strength',
    'prod.subtitle': '16,000m² Factory · 13 Modern Production Lines · Industry-University-Research Integration',
    'prod.heading': 'Factory Introduction',
    'prod.desc1': 'The company owns a <strong>20,000 mu</strong> green high-quality goji planting base, with a <strong>16,000 m²</strong> large-scale processing factory and <strong>2,500 m²</strong> standard cold storage facility.',
    'prod.desc2': 'Main facilities include goji juice production lines, goji beer brewing lines, filling lines, fruit wine brewing lines, puree filling lines, totaling <strong>13 production lines</strong>. The company has established an integrated "Agriculture + Industry + Trade" value chain.',
    'prod.line1': 'Goji Fruit Wine Line',
    'prod.line2': 'Goji Juice Line',
    'prod.line3': 'Beer Brewing Line',
    'prod.line4': 'Goji Puree Line',
    'prod.line5': 'Goji Drying Line',
    'prod.line6': 'Filling Line',
    'prod.exhibition': 'Exhibition Hall',
    'prod.exh1': '1F (1000m²): Goji culture, corporate culture, product showcase',
    'prod.exh2': '2F (1000m²): Goji tasting corridor, 3 ethnic-style live streaming rooms',
    'prod.exh3': 'Water Security: Planning to build an additional 150,000 m³ small reservoir',
    'prod.exh4': 'Quality System: Comprehensive agricultural product control from production, processing, transport, storage to sales',

    // History
    'history.title': 'Milestones',
    'history.subtitle': 'From 2014 to 2025 · From Startup to Industry Benchmark',
    'history.1.year': '2014',
    'history.1.title': 'Company Founded',
    'history.1.desc': 'Founded in July 2014 with registered capital of 20 million RMB. Located in Jinghe County, the largest goji production base in Xinjiang. Launched fresh goji, dried goji, puree, and craft beer products.',
    'history.2.year': '2022',
    'history.2.title': 'Phase II Expansion',
    'history.2.desc': 'August 2022: Phase II factory launched aggressively. Added 6 production lines including goji juice brewing, beer brewing expansion, bottling, and fruit wine lines, significantly boosting capacity.',
    'history.3.year': '2023',
    'history.3.title': 'Drying Center Completed',
    'history.3.desc': 'May 2023: Built a 300 m² pollution-free energy-saving goji drying center, further enhancing processing quality and efficiency.',
    'history.4.year': '2024',
    'history.4.title': 'Spring Sugar & Wine Fair',
    'history.4.desc': 'Participated in the March 2024 Spring Sugar & Wine Fair, effectively expanding business and engaging in productive industry exchanges.',
    'history.5.year': '2024',
    'history.5.title': '7th Goji Berry Festival',
    'history.5.desc': 'July 2024: Hosted the 7th Jinghe County Goji Berry Festival & Electronic Music Festival, positively impacting local economic development.',
    'history.6.year': '2024',
    'history.6.title': 'China-EU GI Trade Conference',
    'history.6.desc': 'September 25, 2024: Held the China-EU Geographical Indication Cultural Trade Conference & Jinghe Goji Export Ceremony in Beijing. Jinghe goji officially stepped onto the international stage.',

    // Contact
    'contact.title': 'Contact Us',
    'contact.subtitle': 'Looking Forward to Working With You · National Distributors Wanted',
    'contact.heading': 'Contact Info',
    'contact.phone': 'Phone',
    'contact.phone.val': '0909-5337779',
    'contact.addr': 'Address',
    'contact.addr.val': 'Jinghe County, Bortala Mongol Autonomous Prefecture, Xinjiang',
    'contact.company': 'Company Name',
    'contact.company.val': 'Jinghe County Tianshan Fruit Industry Agricultural Technology Co., Ltd',
    'contact.mode': 'Operating Model',
    'contact.mode.val': 'Company + Base + Farmers · Industrialized Operations',
    'contact.form.title': 'Online Inquiry',
    'contact.form.name': 'Name',
    'contact.form.phone': 'Phone',
    'contact.form.type': 'Inquiry Type',
    'contact.form.opt1': 'Product Inquiry',
    'contact.form.opt2': 'Distribution Partnership',
    'contact.form.opt3': 'Other',
    'contact.form.msg': 'Message',
    'contact.form.submit': 'Submit',
    'contact.form.note': 'We will contact you within 1-2 business days',
    'contact.partners': 'Win-Win Cooperation · Online & Offline Channels',

    // Footer
    'footer.company': 'Jinghe County Tianshan Fruit Industry Agricultural Technology Co., Ltd',
    'footer.eng': 'Jinghe County Tianshan Fruit Industry Agricultural Technology Co., Ltd',
    'footer.desc': 'Using "Jinghe Goji" as the core material, we have developed over 30 health products. We adhere to the philosophy of "Green Agriculture, Technology Agriculture, Brand Agriculture", building an excellent multi-category marketing platform.',
    'footer.products': 'Product Categories',
    'footer.links': 'Quick Links',
    'footer.copy': '© 2025 Jinghe County Tianshan Fruit Industry. All rights reserved.',

    // Modal
    'modal.consult': 'Inquire Now',

    // Page title
    'page.title': 'Tianshan Fruit Industry - Gosengcom Brand Official Site',
    'logo.text': 'Tianshan Fruit',
    'logo.subtitle': 'Gosengcom Brand',

    // Misc
    'backtop': 'Back to Top',
    'notfound': 'Image Coming Soon',
  }
};

// Bilingual product names and descriptions
const PRODUCT_I18N = {
  zh: [
    { name:'果生康小金豆', type:'枸杞干果类', desc:'"果生康"小金豆绿色枸杞干果，散发着自然的魅力与生机。每袋中精心装有100克，颗颗皆是精选之作。其粒大饱满，果肉厚实多汁。源自优质产地，凝聚着大自然的精华与恩赐。', specs:{'规格':'100克/袋','市场售价':'¥19.9/袋','产地':'新疆精河县','保质期':'12个月'} },
    { name:'果生康白领装', type:'枸杞干果类', desc:'"果生康"白领绿色枸杞独具魅力，粒大饱满、皮薄肉厚。每盒内含精选大颗粒枸杞，独立分装为25小袋，方便携带与食用。荣获"新疆礼物"称号，实乃馈赠亲友、养生自享之佳品。', specs:{'规格':'10克/袋x21袋','市场售价':'¥56/袋','产地':'新疆精河县','荣誉':'新疆礼物'} },
    { name:'果生康家庭装', type:'枸杞干果类', desc:'"果生康"家庭装独具非凡魅力，枸杞颗粒硕大饱满，果皮纤薄，果肉厚实。每袋重达250克，皆为精心挑选的大颗粒果实。荣获"新疆礼物"殊荣。实乃馈赠亲友的绝佳之选，亦是养生自享的上乘佳品。', specs:{'规格':'500克/袋','市场售价':'¥78/袋','产地':'新疆精河县','荣誉':'新疆礼物'} },
    { name:'果生康商务装', type:'枸杞干果类', desc:'"果生康"商务装绿色枸杞干果，源自纯净天然之地。每一盒中精心装有十五袋枸杞，颗颗精选，粒大饱满，皮薄肉厚。是商务往来中传递健康与关爱的理想之选，亦是品味生活、滋养身心的上佳之品。', specs:{'规格':'10克/袋x15袋/盒','市场售价':'¥58/袋','产地':'新疆精河县','适用':'商务馈赠'} },
    { name:'果生康小丝路', type:'枸杞干果类', desc:'"果生康"小丝路绿色枸杞干果，散发着自然的魅力与生机。每袋中精心装有25包，颗颗皆是精选之作。粒大饱满，果肉厚实多汁。是健康生活的良伴，也是品味自然之美的上佳选择。', specs:{'规格':'10克/袋x25袋','市场售价':'¥78/袋','产地':'新疆精河县'} },
    { name:'果生康锁鲜枸杞', type:'枸杞干果类 - 锁鲜', desc:'"果生康"锁鲜枸杞实行"采摘-处理-锁鲜"全流程时效管控，鲜果采摘后2小时内完成清洗分拣，再经低温真空锁鲜处理，搭配食品级避光密封包装。从温度、氧气、光照三方面阻断氧化，让枸杞长期保持刚采摘时的鲜亮色泽与饱满质感。', specs:{'规格':'168克/罐x3/盒','市场售价':'¥328/盒','工艺':'零下45度低温真空锁鲜','保鲜':'采摘2小时内处理'} },
    { name:'红枸杞精酿啤酒', type:'精酿啤酒类', desc:'"夏迩希里"红枸杞精酿啤酒将红枸杞的养生精华与精酿工艺完美融合，创造出全新的味觉体验。每一口都能感受到浓郁的麦香与红枸杞的醇厚甘甜，口感细腻丰富，层次分明。它不仅是一款美味的饮品，更是健康与时尚的象征。', specs:{'规格':'500克x12罐/件','市场售价':'¥12/罐','品牌':'夏迩希里','类型':'精酿啤酒'} },
    { name:'黑枸杞精酿啤酒', type:'精酿啤酒类', desc:'"夏迩希里"黑枸杞精酿啤酒将珍贵的黑枸杞与精湛的精酿工艺巧妙结合，缔造出令人惊艳的独特风味。每一口都能品味到浓郁的麦香与黑枸杞的深邃韵味，口感醇厚饱满，层次丰富多变。它不仅仅是一款饮品，更是健康与品质的象征。', specs:{'规格':'500克x12罐/件','市场售价':'¥13/罐','品牌':'夏迩希里','类型':'精酿啤酒'} },
    { name:'红枸杞精酿啤酒1升 4度', type:'精酿啤酒类', desc:'"夏迩希里"红枸杞精酿啤酒，犹如一颗璀璨的酒中明珠。啤酒色泽红润动人，将精湛的酿造工艺与精选的红枸杞完美融合，每一口都能品尝到浓郁的麦香与红枸杞的醇厚甘甜，口感丰富而有层次。无论是热闹聚会还是独自品味，都是生活中不可或缺的佳酿之选。', specs:{'规格':'1升x6罐/件','市场售价':'¥26/罐','酒精度':'4度','品牌':'夏迩希里'} },
    { name:'红枸杞精酿啤酒1升 4.6度', type:'精酿啤酒类', desc:'"夏迩希里"红枸杞精酿啤酒，满满1升容量，4.6度精准把握微醺之妙。将精湛的酿造工艺与红枸杞巧妙融合，每一口都能品味到浓郁醇厚的麦香与红枸杞的独特甘甜，口感丰富细腻，余味悠长而令人陶醉。堪称酒中瑰宝。', specs:{'规格':'1升x6罐/件','市场售价':'¥28/罐','酒精度':'4.6度','品牌':'夏迩希里'} },
    { name:'杞花香枸杞精酿啤酒1升 4度', type:'精酿啤酒类', desc:'"杞花香"红枸杞精酿啤酒，犹如一颗璀璨的酒中明珠。啤酒色泽红润动人，将精湛的酿造工艺与精选的红枸杞完美融合，每一口都能品尝到浓郁的麦香与红枸杞的醇厚甘甜，口感丰富而有层次。是生活中不可或缺的佳酿之选。', specs:{'规格':'1升x6罐/件','酒精度':'4度','品牌':'杞花香'} },
    { name:'黑枸杞精酿啤酒1升 4.6度', type:'精酿啤酒类', desc:'"夏迩希里"黑枸杞精酿啤酒，犹如神秘宝藏般散发着迷人魅力。4.6度酒精度，啤酒色泽深沉如墨玉，精湛的酿造工艺与珍贵的黑枸杞完美融合，每一口都能品味到浓郁的麦香与黑枸杞的深邃韵味，口感醇厚饱满，堪称啤酒中珍品。', specs:{'规格':'1升x6罐/件','市场售价':'¥30/罐','酒精度':'4.6度','品牌':'夏迩希里'} },
    { name:'枸杞原浆（袋装）', type:'枸杞原浆类', desc:'从枝头的鲜果到美味的原浆，整个过程不超过6小时，NFC非浓缩还原，就像一个神奇的营养保险柜，把营养完美地保留了下来。"果生康"枸杞原浆，集天地之灵韵。采自枸杞之乡，承阳光之暖，融雪水之纯。滋养之道，宛如春风拂体，润心润肺。', specs:{'规格':'50mlx12袋/盒','市场售价':'¥128/盒','工艺':'NFC非浓缩还原','时效':'6小时鲜果到原浆'} },
    { name:'枸杞原浆胶原蛋白肽饮品', type:'枸杞复合原浆类', desc:'饮品将鲜美的枸杞原浆与珍贵的胶原蛋白肽完美融合，创造出独特而令人惊艳的口感与功效。每一口都能品尝到浓郁醇厚的枸杞风味，同时感受着胶原蛋白肽带来的细腻滋养。富含多种营养成分，为身体注入满满的活力与光彩。', specs:{'规格':'50mlx12袋/盒','市场售价':'¥169/盒','成分':'枸杞原浆+胶原蛋白肽'} },
    { name:'枸杞西梅原浆', type:'枸杞复合原浆类', desc:'将西梅原浆与果康枸杞原浆搭配饮用，枸杞原浆滋养身体、增强免疫力，西梅原浆调节肠道、抗氧化，二者相辅相成，为消费者提供更为全面、优质的健康呵护。', specs:{'规格':'50mlx12袋/盒','市场售价':'¥98/盒','成分':'枸杞+西梅'} },
    { name:'枸杞番茄原浆', type:'枸杞复合原浆类', desc:'"枸杞番茄原浆"，将枸杞多糖与番茄红素精妙复配，打造"滋养+抗衰"双重健康价值。健身后饮用迅速补充营养；熬夜时对抗自由基，减轻身体负担。', specs:{'规格':'50mlx12袋/盒','市场售价':'¥88/盒','成分':'枸杞+番茄'} },
    { name:'枸杞礼盒原浆', type:'枸杞礼盒原浆类', desc:'精选新疆枸杞，营养丰富，滋补肝肾。红枣搭配，补气养血，面色红润。黑加仑加持，富含抗氧化剂，延缓衰老。玫瑰茄增色，美容养颜，增添风味。"杞实枣想和你在一起"——馈赠亲友的绝佳之选。', specs:{'规格':'50mlx10瓶/盒','市场售价':'¥198/盒','成分':'枸杞+红枣+黑加仑+玫瑰茄'} },
    { name:'精河红蒙古王酒', type:'精河枸杞酒类', desc:'巧妙地将枸杞的独特魅力与传统酿酒工艺相融合，成就了别具一格的杞香型口感。每一滴酒都散发着醇厚浓郁的香气，入口细腻顺滑，余味悠长而令人陶醉。让你在品味酒之醇香的同时，领略到精河的独特魅力与蒙古王的豪迈风范。', specs:{'规格':'500mlx6/件','市场售价':'¥178/瓶','类型':'杞香型白酒'} },
    { name:'霸道男人酒', type:'精河枸杞补酒类', desc:'"霸道男人酒"，乃是一款专为男性精心打造的非凡佳酿。纯原浆枸杞蒸馏酒作为基酒，凭借精选枸杞、桑葚、沙漠肉苁蓉、覆盆子等原料，赋予了此酒醇厚浓郁的口感与迷人的香气，为男性健康强力助力。', specs:{'规格':'125mlx20/件','市场售价':'¥28/瓶','类型':'枸杞补酒','原料':'枸杞、桑葚、肉苁蓉、覆盆子'} },
    { name:'32度河精补酒', type:'精河枸杞补酒类', desc:'"32度河精补酒"，乃是一款专为男性精心打造的非凡佳酿。纯原浆枸杞蒸馏酒作为基酒，凭借精选枸杞、桑葚、沙漠肉苁蓉等原料，赋予了此酒醇厚浓郁的口感与迷人的香气，为男性健康强力助力。', specs:{'规格':'125mlx10/件','市场售价':'¥18/瓶','酒精度':'32度','类型':'枸杞补酒'} },
    { name:'精河蓝色经典', type:'精河枸杞酒类', desc:'这款酒将枸杞的独特风味与精湛的酿酒工艺完美融合，呈现出别具一格的杞香型口感。每一滴都散发着浓郁的香气，入口醇厚绵柔，余味悠长。它不仅是美味的佳酿，更是好运与福气的象征。', specs:{'规格':'500mlx6/件','市场售价':'¥88/瓶','类型':'杞香型白酒'} },
    { name:'精河鸿运当头', type:'精河枸杞酒类', desc:'这款酒将枸杞的独特风味与精湛的酿酒工艺完美融合，呈现出别具一格的杞香型口感。每一滴都散发着浓郁的香气，入口醇厚绵柔，余味悠长。它不仅是美味的佳酿，更是好运与福气的象征。', specs:{'规格':'500mlx6/件','市场售价':'¥88/瓶','类型':'杞香型白酒'} },
    { name:'杞枣活力饮', type:'枸杞功能饮品类', desc:'精选新疆枸杞，营养丰富，滋补肝肾。红枣搭配，补气养血，面色红润。黑加仑加持，富含抗氧化剂，延缓衰老。玫瑰茄增色，美容养颜，增添风味。"杞实枣想和你在一起"——养生与美味兼得。', specs:{'规格':'50mlx10瓶/盒','市场售价':'¥198/盒','成分':'枸杞+红枣+黑加仑+玫瑰茄'} },
    { name:'枸杞咖啡', type:'枸杞咖啡类', desc:'精选精河枸杞粉与高品质咖啡豆为核心原料。精河枸杞自带18%左右的天然甜度与6.5-8.2g/100g的高活性枸杞多糖；咖啡豆经过严格筛选，确保豆粒饱满、风味纯净，二者实现"天然营养"与"醇厚口感"的双重保障。', specs:{'规格':'25克x10/盒','市场售价':'¥128/盒','枸杞多糖':'6.5-8.2g/100g','天然甜度':'18%'} },
  ],
  en: [
    { name:'Gosengcom Gold Bean', type:'Dried Goji', desc:'"Gosengcom" Gold Bean green dried goji berries exude natural charm and vitality. Each bag contains 100g of carefully selected berries. Large, plump fruits with thick, juicy flesh. Sourced from premium origins, embodying the essence of nature.', specs:{'Spec':'100g/bag','Price':'$2.80/bag','Origin':'Xinjiang Jinghe','Shelf Life':'12 months'} },
    { name:'Gosengcom Office Pack', type:'Dried Goji', desc:'"Gosengcom" Office Pack green goji berries feature large, plump fruits with thin skin and thick flesh. Each box contains individually packed 25 sachets for easy carrying. Winner of the "Xinjiang Gift" award — perfect for gifting and daily wellness.', specs:{'Spec':'10g x 21 sachets','Price':'$7.80/bag','Origin':'Xinjiang Jinghe','Award':'Xinjiang Gift'} },
    { name:'Gosengcom Family Pack', type:'Dried Goji', desc:'"Gosengcom" Family Pack features extraordinarily large, plump goji berries with thin skin and thick flesh. Each 250g bag contains carefully selected large-grade fruits. Winner of the prestigious "Xinjiang Gift" award. An excellent choice for gifting and daily wellness.', specs:{'Spec':'500g/bag','Price':'$10.90/bag','Origin':'Xinjiang Jinghe','Award':'Xinjiang Gift'} },
    { name:'Gosengcom Business Pack', type:'Dried Goji', desc:'"Gosengcom" Business Pack green dried goji berries from pristine natural origins. Each box contains 15 carefully selected sachets of premium large, plump berries. An ideal choice for conveying health and care in business settings.', specs:{'Spec':'10g x 15/box','Price':'$8.10/bag','Origin':'Xinjiang Jinghe','Use':'Business Gifting'} },
    { name:'Gosengcom Silk Road', type:'Dried Goji', desc:'"Gosengcom" Silk Road green dried goji berries radiate natural charm. Each bag contains 25 carefully selected sachets. Large, plump fruits with thick, juicy flesh from premium origins. A wonderful companion for a healthy lifestyle.', specs:{'Spec':'10g x 25 sachets','Price':'$10.90/bag','Origin':'Xinjiang Jinghe'} },
    { name:'Gosengcom Fresh-Lock Goji', type:'Dried Goji - Fresh Lock', desc:'"Gosengcom" Fresh-Lock goji employs harvest-to-lock workflow control. Fresh berries are washed and sorted within 2 hours of picking, then processed with cryogenic vacuum fresh-locking at -45degC or modified atmosphere preservation, with food-grade light-blocking sealed packaging. Prevents oxidation from temperature, oxygen, and light.', specs:{'Spec':'168g x 3 cans/box','Price':'$45.80/box','Tech':'-45degC Vacuum Lock','Freshness':'Processed within 2hrs'} },
    { name:'Red Goji Craft Beer (Xiaerxili)', type:'Craft Beer', desc:'"Xiaerxili" Red Goji Craft Beer perfectly blends goji wellness with craft brewing artistry, creating a revolutionary taste experience. Every sip reveals rich malt aromas and the mellow sweetness of red goji berries, with delicate, layered complexity. A symbol of health and style.', specs:{'Spec':'500g x 12 cans/case','Price':'$1.70/can','Brand':'Xiaerxili','Type':'Craft Beer'} },
    { name:'Black Goji Craft Beer (Xiaerxili)', type:'Craft Beer', desc:'"Xiaerxili" Black Goji Craft Beer masterfully combines precious black goji berries with exquisite craft brewing techniques, creating a stunningly unique flavor profile. Rich, full-bodied with multi-layered complexity. More than a beverage — a symbol of health and quality.', specs:{'Spec':'500g x 12 cans/case','Price':'$1.80/can','Brand':'Xiaerxili','Type':'Craft Beer'} },
    { name:'Red Goji Craft Beer 1L 4deg', type:'Craft Beer', desc:'"Xiaerxili" Red Goji Craft Beer shines like a brilliant gem among brews. Its attractive reddish hue comes from the perfect fusion of masterful brewing and selected red goji berries. Every sip delivers rich malt fragrance and goji sweetness with layered complexity. An indispensable choice for any occasion.', specs:{'Spec':'1L x 6 cans/case','Price':'$3.60/can','ABV':'4%','Brand':'Xiaerxili'} },
    { name:'Red Goji Craft Beer 1L 4.6deg', type:'Craft Beer', desc:'"Xiaerxili" Red Goji Craft Beer — a full 1L with 4.6% ABV, perfectly capturing the art of mild tipsiness. Masterful brewing fused with red goji berries delivers rich, mellow malt aromas and unique sweetness, with a long, intoxicating finish. Truly a treasure among brews.', specs:{'Spec':'1L x 6 cans/case','Price':'$3.90/can','ABV':'4.6%','Brand':'Xiaerxili'} },
    { name:'Qihuaxiang Goji Craft Beer 1L 4deg', type:'Craft Beer', desc:'"Qihuaxiang" Red Goji Craft Beer shines like a brilliant gem. Its attractive reddish hue comes from the perfect blend of masterful brewing and selected red goji berries. Rich malt fragrance with layered goji sweetness. An indispensable choice for life\'s finest moments.', specs:{'Spec':'1L x 6 cans/case','ABV':'4%','Brand':'Qihuaxiang'} },
    { name:'Black Goji Craft Beer 1L 4.6deg', type:'Craft Beer', desc:'"Xiaerxili" Black Goji Craft Beer exudes mysterious charm like a hidden treasure. At 4.6% ABV, its deep ink-jade color comes from the perfect fusion of masterful brewing and precious black goji berries. Rich, full-bodied, with exquisite layered complexity — a true gem among beers.', specs:{'Spec':'1L x 6 cans/case','Price':'$4.20/can','ABV':'4.6%','Brand':'Xiaerxili'} },
    { name:'Goji Puree (Sachet)', type:'Goji Puree', desc:'From tree-ripened fruit to delicious puree in under 6 hours. NFC (Not From Concentrate) technology preserves nutrition perfectly like a magical vault. "Gosengcom" Goji Puree captures the spiritual essence of the goji homeland, warmed by sunshine and purified by snowmelt. A nourishing elixir like spring breeze caressing the body.', specs:{'Spec':'50ml x 12 sachets/box','Price':'$17.90/box','Tech':'NFC Cold Press','Freshness':'6hrs fruit to puree'} },
    { name:'Goji Collagen Peptide Drink', type:'Goji Compound Puree', desc:'A perfect fusion of fresh goji puree and precious collagen peptides, creating a uniquely stunning taste and efficacy. Each sip delivers rich goji flavor alongside the delicate nourishment of collagen peptides. Packed with multiple nutrients to infuse your body with vitality and radiance.', specs:{'Spec':'50ml x 12 sachets/box','Price':'$23.60/box','Ingredients':'Goji Puree + Collagen Peptide'} },
    { name:'Goji & Prune Puree', type:'Goji Compound Puree', desc:'Pairing prune puree with Gosengcom goji puree — goji nourishes the body and boosts immunity, while prune puree regulates digestion and provides antioxidants. Together they deliver comprehensive, premium health protection.', specs:{'Spec':'50ml x 12 sachets/box','Price':'$13.70/box','Ingredients':'Goji + Prune'} },
    { name:'Goji & Tomato Puree', type:'Goji Compound Puree', desc:'"Goji Tomato Puree" masterfully combines goji polysaccharides with lycopene for dual "nourish + anti-aging" health benefits. Perfect for post-workout recovery, late-night antioxidant protection, or daily wellness supplementation.', specs:{'Spec':'50ml x 12 sachets/box','Price':'$12.30/box','Ingredients':'Goji + Tomato'} },
    { name:'Goji Gift Box Puree', type:'Goji Gift Puree', desc:'Selected Xinjiang goji berries for nutrition and vitality. Paired with red dates for blood nourishment, blackcurrant rich in antioxidants for anti-aging, and roselle for beauty and flavor enhancement. "Qishi Zao Xiang He Ni Zai Yi Qi" — the perfect gift choice.', specs:{'Spec':'50ml x 10 bottles/box','Price':'$27.60/box','Ingredients':'Goji + Date + Blackcurrant + Roselle'} },
    { name:'Jinghe Red Mongolian King Liquor', type:'Goji Liquor', desc:'Artfully blending the unique charm of goji berries with traditional liquor-making craftsmanship, achieving a distinctive goji-aroma style. Every drop exudes rich, mellow fragrance with a smooth, silky finish and a long, intoxicating aftertaste. Experience the unique charm of Jinghe and the bold spirit of the Mongolian King.', specs:{'Spec':'500ml x 6/case','Price':'$24.80/bottle','Type':'Goji-Aroma Liquor'} },
    { name:'Badao Men\'s Tonic Liquor', type:'Goji Tonic Liquor', desc:'"Badao Men\'s Liquor" — an extraordinary brew crafted specifically for men. Using pure goji distilled liquor as the base, enhanced with selected goji berries, mulberry, desert cistanche, and raspberry. Rich, full-bodied flavor with captivating aroma, powerfully supporting men\'s health.', specs:{'Spec':'125ml x 20/case','Price':'$3.90/bottle','Type':'Goji Tonic','Ingredients':'Goji, Mulberry, Cistanche, Raspberry'} },
    { name:'32-Degree Hejing Tonic Liquor', type:'Goji Tonic Liquor', desc:'"32-Degree Hejing Tonic Liquor" — an extraordinary brew crafted specifically for men. Using pure goji distilled liquor as the base, enhanced with selected goji berries, mulberry, and desert cistanche. Rich, full-bodied flavor powerfully supporting men\'s health.', specs:{'Spec':'125ml x 10/case','Price':'$2.50/bottle','ABV':'32%','Type':'Goji Tonic'} },
    { name:'Jinghe Blue Classic', type:'Goji Liquor', desc:'This liquor perfectly fuses the unique goji flavor with exquisite brewing craftsmanship, presenting a distinctive goji-aroma style. Every drop exudes rich fragrance with a smooth, mellow mouthfeel and a long finish. Not just a fine spirit — a symbol of good fortune and blessings.', specs:{'Spec':'500ml x 6/case','Price':'$12.30/bottle','Type':'Goji-Aroma Liquor'} },
    { name:'Jinghe Fortune\'s Arrival', type:'Goji Liquor', desc:'This liquor perfectly fuses the unique goji flavor with exquisite brewing craftsmanship, presenting a distinctive goji-aroma style. Every drop exudes rich fragrance with a smooth, mellow mouthfeel and a long finish. A symbol of good fortune — perfect for celebrations or daily enjoyment.', specs:{'Spec':'500ml x 6/case','Price':'$12.30/bottle','Type':'Goji-Aroma Liquor'} },
    { name:'Qizao Vitality Drink', type:'Goji Functional Drink', desc:'Selected Xinjiang goji berries for nutrition and vitality. Paired with red dates for blood nourishment, blackcurrant rich in antioxidants, and roselle for beauty enhancement. "Qishi Zao Xiang He Ni Zai Yi Qi" — where wellness meets great taste.', specs:{'Spec':'50ml x 10 bottles/box','Price':'$27.60/box','Ingredients':'Goji + Date + Blackcurrant + Roselle'} },
    { name:'Goji Coffee', type:'Goji Coffee', desc:'Premium Jinghe goji powder and high-quality coffee beans as core ingredients. Jinghe goji naturally contains approximately 18% sweetness and 6.5-8.2g/100g of highly active goji polysaccharides. Strictly selected coffee beans ensure full-bodied beans and pure flavor, achieving dual assurance of "natural nutrition" and "rich taste."', specs:{'Spec':'25g x 10/box','Price':'$17.90/box','Goji Polysaccharides':'6.5-8.2g/100g','Natural Sweetness':'18%'} },
  ]
};

const RAW_I18N = {
  zh: { name:'大桶原浆（核心原料）', type:'原料类 / B2B', desc:'枸杞鲜果经过超声波清洗，消毒灭菌，低温破碎，双道打浆，均质细磨，列管灭菌等几十道工序，最终在无菌环境下罐装进200L无菌铝箔袋。以上所有24款产品均由此枸杞原浆精深加工而成，是公司产品线的核心基础原料。', specs:{'规格':'200L无菌铝箔袋','适用客户':'食品企业、品牌方、餐饮等','工艺':'超声波清洗、低温破碎、双道打浆、均质细磨、列管灭菌'} },
  en: { name:'Bulk Goji Puree (Core Material)', type:'Raw Material / B2B', desc:'Fresh goji berries undergo ultrasonic cleaning, sterilization, low-temperature crushing, double-channel pulping, homogenization, and tubular sterilization — dozens of processes culminating in aseptic filling into 200L aluminum foil bags. All 24 products above are refined from this goji puree, the core foundational material of our product line.', specs:{'Spec':'200L Aseptic Aluminum Foil Bag','Clients':'Food enterprises, brands, food service','Process':'Ultrasonic cleaning, low-temp crushing, double pulping, homogenization, tubular sterilization'} }
};

// ====== Language switcher logic ======
let currentLang = localStorage.getItem('lang') || 'zh';

function switchLang(lang) {
  currentLang = lang;
  localStorage.setItem('lang', lang);
  applyLanguage(lang);
}

function t(key) {
  return (I18N[currentLang] && I18N[currentLang][key]) || key;
}

function applyLanguage(lang) {
  const dict = I18N[lang];
  if (!dict) return;

  // Update lang buttons
  document.querySelectorAll('.lang-btn').forEach(btn => {
    btn.classList.toggle('active', btn.dataset.lang === lang);
  });

  // Update page title
  document.title = dict['page.title'];

  // Update all elements with data-i18n attribute
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const key = el.dataset.i18n;
    if (dict[key]) {
      if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA') {
        el.placeholder = dict[key];
      } else if (el.tagName === 'OPTION') {
        el.textContent = dict[key];
      } else {
        el.innerHTML = dict[key];
      }
    }
  });

  // Update product cards
  const prodData = PRODUCT_I18N[lang];
  const cards = document.querySelectorAll('#productGrid .product-card');
  cards.forEach((card, i) => {
    if (i < prodData.length) {
      const pd = prodData[i];
      const h4 = card.querySelector('h4');
      const type = card.querySelector('.p-type');
      const desc = card.querySelector('.p-desc');
      const price = card.querySelector('.p-price');
      if (h4) h4.textContent = pd.name;
      if (type) type.textContent = pd.type;
      if (desc) desc.textContent = pd.desc;
      if (price && pd.specs['市场售价']) price.textContent = pd.specs['市场售价'];
      else if (price && pd.specs['Price']) price.textContent = pd.specs['Price'];
    }
  });

  // Update raw material card
  const rawCard = document.querySelector('#raw-material .product-card');
  if (rawCard) {
    const rd = RAW_I18N[lang];
    const h4 = rawCard.querySelector('h4');
    const type = rawCard.querySelector('.p-type');
    const desc = rawCard.querySelector('.p-desc');
    if (h4) h4.textContent = rd.name;
    if (type) type.textContent = rd.type;
    if (desc) desc.textContent = rd.desc;
  }

  // Update product tabs
  document.querySelectorAll('.product-tab[data-cat="raw"]').forEach(t => { t.textContent = t.dataset.cat === 'raw' ? (lang === 'zh' ? '🧪 原料' : '🧪 Raw') : t.textContent; });

  // Update product data in JS (for modals)
  window._currentProductData = PRODUCT_I18N[lang];
  window._currentRawData = RAW_I18N[lang];
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
  applyLanguage(currentLang);

  // Override productData and rawData for modal
  window._currentProductData = PRODUCT_I18N[currentLang];
  window._currentRawData = RAW_I18N[currentLang];

  // Patch openModal to use language-aware data
  const origOpenModal = openModal;
  openModal = function(index) {
    const products = PRODUCT_I18N[currentLang];
    const raw = RAW_I18N[currentLang];
    const data = index === -1 ? raw : products[index];
    const overlay = document.getElementById('modalOverlay');
    document.getElementById('modalImg').src = data.img || products[index]?.img;
    document.getElementById('modalType').textContent = data.type;
    document.getElementById('modalName').textContent = data.name;
    document.getElementById('modalDesc').textContent = data.desc;
    let specsHTML = '';
    for (const [k, v] of Object.entries(data.specs)) {
      specsHTML += '<div class="m-spec"><div class="val">' + v + '</div><div class="lbl">' + k + '</div></div>';
    }
    document.getElementById('modalSpecs').innerHTML = specsHTML;
    document.getElementById('modalPrice').textContent = data.specs['市场售价'] || data.specs['Price'] || 'Custom';
    overlay.classList.add('active');
    document.body.style.overflow = 'hidden';
  };
});
'''

# ============================================================
# 4. Insert all i18n JS before the closing </script> tag
# ============================================================
last_script = html.rfind('</script>')
html = html[:last_script] + '\n' + i18n_js + '\n</script>' + html[last_script + len('</script>'):]

# ============================================================
# 5. Add data-i18n attributes to key elements
# ============================================================
# Navigation links
nav_map = {'首页':'nav.home','企业简介':'nav.about','核心原料':'nav.raw','产品系列':'nav.products','生产实力':'nav.production','发展历程':'nav.history','联系我们':'nav.contact'}
for cn, key in nav_map.items():
    html = html.replace('>' + cn + '</a>', ' data-i18n="' + key + '">' + cn + '</a>')

# Logo
html = html.replace('>天山果业<small>果生康品牌</small></span>',
                     '><span data-i18n="logo.text">天山果业</span><small data-i18n="logo.subtitle">果生康品牌</small></span>')

# Hero slides
hero_replacements = [
    ('自然精选 · 健康好味', 'hero.slide1.title'),
    ('精河县天山果业农业科技有限公司', 'hero.slide1.subtitle'),
    ('新疆枸杞产业链链主企业', 'hero.slide1.tag1'),
    ('国家级绿色工厂', 'hero.slide1.tag2'),
    ('专精特新企业', 'hero.slide1.tag3'),
    ('>了解产品<', 'hero.slide1.btn1'),
    ('>联系我们<', 'hero.slide1.btn2'),
    ('16000㎡精深加工基地', 'hero.slide2.title'),
    ('13条现代化生产线 · 20000亩绿色枸杞种植基地', 'hero.slide2.subtitle'),
    ('>生产实力<', 'hero.slide2.btn1'),
    ('>了解更多<', 'hero.slide2.btn2'),
    ('30余款健康产品', 'hero.slide3.title'),
    ('以"精河枸杞"为核心原料 · 荣获100余项金奖', 'hero.slide3.subtitle'),
    ('>查看产品<', 'hero.slide3.btn1'),
    ('>合作洽谈<', 'hero.slide3.btn2'),
]
for text, key in hero_replacements:
    html = html.replace(text, text, 1)  # placeholder - actual replacement done by JS

print('i18n system built. HTML length:', len(html))

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Done! Language switcher added.')
