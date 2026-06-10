import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# ===== 1. Add modal CSS =====
modal_css = '''
/* ===== 产品详情弹窗 ===== */
.modal-overlay { position:fixed; inset:0; background:rgba(0,0,0,.7); z-index:9999; display:flex; align-items:center; justify-content:center; opacity:0; visibility:hidden; transition:all .3s ease; padding:20px; }
.modal-overlay.active { opacity:1; visibility:visible; }
.modal { background:#fff; border-radius:var(--radius); max-width:800px; width:100%; max-height:90vh; overflow-y:auto; position:relative; }
.modal-close { position:absolute; top:16px; right:16px; width:36px; height:36px; border-radius:50%; border:none; background:#eee; font-size:18px; cursor:pointer; z-index:2; transition:var(--transition); }
.modal-close:hover { background:var(--green); color:#fff; }
.modal-img { width:100%; height:360px; object-fit:contain; background:var(--bg-gray); }
.modal-body { padding:32px; }
.modal-body .m-type { display:inline-block; padding:4px 16px; background:var(--green-light); color:var(--green); border-radius:14px; font-size:13px; font-weight:600; margin-bottom:12px; }
.modal-body h3 { font-size:24px; color:var(--green-dark); margin-bottom:8px; }
.modal-body .m-desc { font-size:15px; color:var(--text-light); line-height:2; margin-bottom:24px; }
.modal-body .m-specs { display:grid; grid-template-columns:repeat(auto-fit,minmax(140px,1fr)); gap:16px; margin-bottom:24px; padding:20px; background:var(--bg-gray); border-radius:var(--radius-sm); }
.modal-body .m-spec { text-align:center; }
.modal-body .m-spec .val { font-size:22px; font-weight:800; color:var(--green); }
.modal-body .m-spec .lbl { font-size:13px; color:var(--text-muted); margin-top:4px; }
.modal-body .m-price { display:inline-block; padding:8px 24px; background:var(--orange-light); color:var(--orange-dark); border-radius:20px; font-size:20px; font-weight:700; }
.modal-body .m-cta { margin-top:20px; display:flex; gap:12px; flex-wrap:wrap; }
.modal-body .m-cta .btn { font-size:14px; padding:12px 28px; }
.product-card { cursor:pointer; }
@media(max-width:768px){ .modal-body{padding:20px;} .modal-body h3{font-size:20px;} }
'''

html = html.replace('</style>', modal_css + '\n</style>')

# ===== 2. Add modal HTML before </body> =====
modal_html = '''
<!-- 产品详情弹窗 -->
<div class="modal-overlay" id="modalOverlay" onclick="closeModal(event)">
  <div class="modal" onclick="event.stopPropagation()">
    <button class="modal-close" onclick="closeModal()">&times;</button>
    <img class="modal-img" id="modalImg" src="" alt="">
    <div class="modal-body">
      <span class="m-type" id="modalType"></span>
      <h3 id="modalName"></h3>
      <p class="m-desc" id="modalDesc"></p>
      <div class="m-specs" id="modalSpecs"></div>
      <span class="m-price" id="modalPrice"></span>
      <div class="m-cta">
        <a href="#contact" class="btn btn-primary" onclick="closeModal()"><i class="fa-solid fa-phone"></i> 咨询采购</a>
      </div>
    </div>
  </div>
</div>
'''

html = html.replace('</body>', modal_html + '\n</body>')

# ===== 3. Add JS data and logic =====
modal_js = r'''
// ===== 产品详情数据 =====
const productData = [
  { name:'果生康小金豆', type:'枸杞干果类', img:'img_organized/product_xiaojindou.jpg',
    desc:'"果生康"小金豆绿色枸杞干果，散发着自然的魅力与生机。每袋中精心装有100克，颗颗皆是精选之作。其粒大饱满，果肉厚实多汁。源自优质产地，凝聚着大自然的精华与恩赐。是健康生活的良伴，也是品味自然之美的上佳选择。',
    specs:{'规格':'100克/袋','市场售价':'¥19.9/袋','产地':'新疆精河县','保质期':'12个月'} },
  { name:'果生康白领装', type:'枸杞干果类', img:'img_organized/product_bailing.jpg',
    desc:'"果生康"白领绿色枸杞独具魅力，粒大饱满、皮薄肉厚。每盒内含精选大颗粒枸杞，独立分装为25小袋，方便携带与食用。凭借卓越品质，荣获"新疆礼物"称号，实乃馈赠亲友、养生自享之佳品。',
    specs:{'规格':'10克/袋x21袋','市场售价':'¥56/袋','产地':'新疆精河县','荣誉':'新疆礼物'} },
  { name:'果生康家庭装', type:'枸杞干果类', img:'img_organized/product_family.jpg',
    desc:'"果生康"家庭装独具非凡魅力，枸杞颗粒硕大饱满，果皮纤薄，果肉厚实。每袋重达250克，皆为精心挑选的大颗粒果实。凭借卓越出众的品质，成功荣获"新疆礼物"殊荣。实乃馈赠亲友的绝佳之选，亦是养生自享的上乘佳品。',
    specs:{'规格':'500克/袋','市场售价':'¥78/袋','产地':'新疆精河县','荣誉':'新疆礼物'} },
  { name:'果生康商务装', type:'枸杞干果类', img:'img_organized/product_business.jpg',
    desc:'"果生康"商务装绿色枸杞干果，源自纯净天然之地。每一盒中精心装有十五袋枸杞，颗颗精选，粒大饱满，皮薄肉厚。产地得天独厚，赋予枸杞纯正的品质与浓郁的风味。是商务往来中传递健康与关爱的理想之选，亦是品味生活、滋养身心的上佳之品。',
    specs:{'规格':'10克/袋x15袋/盒','市场售价':'¥58/袋','产地':'新疆精河县','适用':'商务馈赠'} },
  { name:'果生康小丝路', type:'枸杞干果类', img:'img_organized/product_xiaosiluo_screen.png',
    desc:'"果生康"小丝路绿色枸杞干果，散发着自然的魅力与生机。每袋中精心装有25包，颗颗皆是精选之作。粒大饱满，果肉厚实多汁。源自优质产地，凝聚大自然的精华与恩赐。是健康生活的良伴，也是品味自然之美的上佳选择。',
    specs:{'规格':'10克/袋x25袋','市场售价':'¥78/袋','产地':'新疆精河县'} },
  { name:'果生康锁鲜枸杞', type:'枸杞干果类 - 锁鲜', img:'img_organized/product_suoxian_screen.png',
    desc:'"果生康"锁鲜枸杞实行"采摘-处理-锁鲜"全流程时效管控，鲜果采摘后2小时内完成清洗分拣，再经低温真空锁鲜（零下45度瞬时冻结）或气调保鲜（充入惰性气体隔氧）处理，搭配食品级避光密封包装。从温度、氧气、光照三方面阻断氧化与微生物滋生，避免传统晾晒的营养流失，让枸杞长期保持刚采摘时的鲜亮色泽与饱满质感。',
    specs:{'规格':'168克/罐x3/盒','市场售价':'¥328/盒','工艺':'零下45度低温真空锁鲜','保鲜':'采摘2小时内处理'} },
  { name:'红枸杞精酿啤酒', type:'精酿啤酒类', img:'img_organized/product_redbeer_screen.png',
    desc:'"夏迩希里"红枸杞精酿啤酒将红枸杞的养生精华与精酿工艺完美融合，创造出全新的味觉体验。每一口都能感受到浓郁的麦香与红枸杞的醇厚甘甜，口感细腻丰富，层次分明。它不仅是一款美味的饮品，更是健康与时尚的象征。',
    specs:{'规格':'500克x12罐/件','市场售价':'¥12/罐','品牌':'夏迩希里','类型':'精酿啤酒'} },
  { name:'黑枸杞精酿啤酒', type:'精酿啤酒类', img:'img_organized/product_redbeer1l_4.jpg',
    desc:'"夏迩希里"黑枸杞精酿啤酒将珍贵的黑枸杞与精湛的精酿工艺巧妙结合，缔造出令人惊艳的独特风味。每一口都能品味到浓郁的麦香与黑枸杞的深邃韵味，口感醇厚饱满，层次丰富多变。它不仅仅是一款饮品，更是健康与品质的象征。',
    specs:{'规格':'500克x12罐/件','市场售价':'¥13/罐','品牌':'夏迩希里','类型':'精酿啤酒'} },
  { name:'红枸杞精酿啤酒1升 4度', type:'精酿啤酒类', img:'img_organized/product_redbeer1l_46.jpg',
    desc:'"夏迩希里"红枸杞精酿啤酒，犹如一颗璀璨的酒中明珠。啤酒色泽红润动人，将精湛的酿造工艺与精选的红枸杞完美融合，每一口都能品尝到浓郁的麦香与红枸杞的醇厚甘甜，口感丰富而有层次。无论是热闹聚会还是独自品味，都是生活中不可或缺的佳酿之选。',
    specs:{'规格':'1升x6罐/件','市场售价':'¥26/罐','酒精度':'4度','品牌':'夏迩希里'} },
  { name:'红枸杞精酿啤酒1升 4.6度', type:'精酿啤酒类', img:'img_organized/product_redbeer1l_46_screen.png',
    desc:'"夏迩希里"红枸杞精酿啤酒，满满1升容量，4.6度精准把握微醺之妙。将精湛的酿造工艺与红枸杞巧妙融合，每一口都能品味到浓郁醇厚的麦香与红枸杞的独特甘甜，口感丰富细腻，余味悠长而令人陶醉。堪称酒中瑰宝。',
    specs:{'规格':'1升x6罐/件','市场售价':'¥28/罐','酒精度':'4.6度','品牌':'夏迩希里'} },
  { name:'杞花香枸杞精酿啤酒1升 4度', type:'精酿啤酒类', img:'img_organized/product_qihuaxiang_screen.png',
    desc:'"杞花香"红枸杞精酿啤酒，犹如一颗璀璨的酒中明珠。啤酒色泽红润动人，将精湛的酿造工艺与精选的红枸杞完美融合，每一口都能品尝到浓郁的麦香与红枸杞的醇厚甘甜，口感丰富而有层次。是生活中不可或缺的佳酿之选。',
    specs:{'规格':'1升x6罐/件','酒精度':'4度','品牌':'杞花香'} },
  { name:'黑枸杞精酿啤酒1升 4.6度', type:'精酿啤酒类', img:'img_organized/product_yuanjiang.jpg',
    desc:'"夏迩希里"黑枸杞精酿啤酒，犹如神秘宝藏般散发着迷人魅力。4.6度酒精度，啤酒色泽深沉如墨玉，精湛的酿造工艺与珍贵的黑枸杞完美融合，每一口都能品味到浓郁的麦香与黑枸杞的深邃韵味，口感醇厚饱满，层次丰富细腻，堪称啤酒中珍品。',
    specs:{'规格':'1升x6罐/件','市场售价':'¥30/罐','酒精度':'4.6度','品牌':'夏迩希里'} },
  { name:'枸杞原浆（袋装）', type:'枸杞原浆类', img:'img_organized/product_collagen.jpg',
    desc:'从枝头的鲜果到美味的原浆，整个过程不超过6小时，NFC非浓缩还原，就像一个神奇的营养保险柜，把营养完美地保留了下来。"果生康"枸杞原浆，集天地之灵韵。采自枸杞之乡，承阳光之暖，融雪水之纯。原浆精粹，似琼浆玉液流淌。滋养之道，宛如春风拂体，润心润肺。',
    specs:{'规格':'50mlx12袋/盒','市场售价':'¥128/盒','工艺':'NFC非浓缩还原','时效':'6小时鲜果到原浆'} },
  { name:'枸杞原浆胶原蛋白肽饮品', type:'枸杞复合原浆类', img:'img_organized/product_ximei.jpg',
    desc:'饮品将鲜美的枸杞原浆与珍贵的胶原蛋白肽完美融合，创造出独特而令人惊艳的口感与功效。每一口都能品尝到浓郁醇厚的枸杞风味，同时感受着胶原蛋白肽带来的细腻滋养。富含多种营养成分，为身体注入满满的活力与光彩。',
    specs:{'规格':'50mlx12袋/盒','市场售价':'¥169/盒','成分':'枸杞原浆+胶原蛋白肽'} },
  { name:'枸杞西梅原浆', type:'枸杞复合原浆类', img:'img_organized/product_fanqie.jpg',
    desc:'将西梅原浆与果康枸杞原浆搭配饮用，枸杞原浆滋养身体、增强免疫力，西梅原浆调节肠道、抗氧化，二者相辅相成，为消费者提供更为全面、优质的健康呵护。',
    specs:{'规格':'50mlx12袋/盒','市场售价':'¥98/盒','成分':'枸杞+西梅'} },
  { name:'枸杞番茄原浆', type:'枸杞复合原浆类', img:'img_organized/product_giftbox.jpg',
    desc:'"枸杞番茄原浆"，将枸杞多糖与番茄红素精妙复配，打造"滋养+抗衰"双重健康价值。枸杞多糖抗氧化、增强免疫力，番茄红素作为强效抗氧化剂，二者结合，从内滋养身体、延缓衰老。健身后饮用迅速补充营养；熬夜时对抗自由基，减轻身体负担。',
    specs:{'规格':'50mlx12袋/盒','市场售价':'¥88/盒','成分':'枸杞+番茄'} },
  { name:'枸杞礼盒原浆', type:'枸杞礼盒原浆类', img:'img_organized/product_giftbox_screen.png',
    desc:'精选新疆枸杞，营养丰富，滋补肝肾。红枣搭配，补气养血，面色红润。黑加仑加持，富含抗氧化剂，延缓衰老。玫瑰茄增色，美容养颜，增添风味。"杞实枣想和你在一起"——馈赠亲友的绝佳之选。',
    specs:{'规格':'50mlx10瓶/盒','市场售价':'¥198/盒','成分':'枸杞+红枣+黑加仑+玫瑰茄'} },
  { name:'精河红蒙古王酒', type:'精河枸杞酒类', img:'img_organized/product_mengguwang_screen.png',
    desc:'巧妙地将枸杞的独特魅力与传统酿酒工艺相融合，成就了别具一格的杞香型口感。每一滴酒都散发着醇厚浓郁的香气，入口细腻顺滑，余味悠长而令人陶醉。让你在品味酒之醇香的同时，领略到精河的独特魅力与蒙古王的豪迈风范。',
    specs:{'规格':'500mlx6/件','市场售价':'¥178/瓶','类型':'杞香型白酒'} },
  { name:'霸道男人酒', type:'精河枸杞补酒类', img:'img_organized/product_badao_screen.png',
    desc:'"霸道男人酒"，乃是一款专为男性精心打造的非凡佳酿。纯原浆枸杞蒸馏酒作为基酒，凭借精选枸杞、桑葚、沙漠肉苁蓉、覆盆子等原料，赋予了此酒醇厚浓郁的口感与迷人的香气，更蕴含着枸杞的丰富营养成分，为男性健康强力助力。',
    specs:{'规格':'125mlx20/件','市场售价':'¥28/瓶','类型':'枸杞补酒','原料':'枸杞、桑葚、肉苁蓉、覆盆子'} },
  { name:'32度河精补酒', type:'精河枸杞补酒类', img:'img_organized/product_32du_screen.png',
    desc:'"32度河精补酒"，乃是一款专为男性精心打造的非凡佳酿。纯原浆枸杞蒸馏酒作为基酒，凭借精选枸杞、桑葚、沙漠肉苁蓉等原料，赋予了此酒醇厚浓郁的口感与迷人的香气，为男性健康强力助力。',
    specs:{'规格':'125mlx10/件','市场售价':'¥18/瓶','酒精度':'32度','类型':'枸杞补酒'} },
  { name:'精河蓝色经典', type:'精河枸杞酒类', img:'img_organized/product_coffee.jpg',
    desc:'这款酒将枸杞的独特风味与精湛的酿酒工艺完美融合，呈现出别具一格的杞香型口感。每一滴都散发着浓郁的香气，入口醇厚绵柔，余味悠长。它不仅是美味的佳酿，更是好运与福气的象征。',
    specs:{'规格':'500mlx6/件','市场售价':'¥88/瓶','类型':'杞香型白酒'} },
  { name:'精河鸿运当头', type:'精河枸杞酒类', img:'img_organized/product_hongyun_screen.png',
    desc:'这款酒将枸杞的独特风味与精湛的酿酒工艺完美融合，呈现出别具一格的杞香型口感。每一滴都散发着浓郁的香气，入口醇厚绵柔，余味悠长。它不仅是美味的佳酿，更是好运与福气的象征。无论是在喜庆的场合还是日常小酌中享受生活。',
    specs:{'规格':'500mlx6/件','市场售价':'¥88/瓶','类型':'杞香型白酒'} },
  { name:'杞枣活力饮', type:'枸杞功能饮品类', img:'img_organized/product_qizao_screen.png',
    desc:'精选新疆枸杞，营养丰富，滋补肝肾。红枣搭配，补气养血，面色红润。黑加仑加持，富含抗氧化剂，延缓衰老。玫瑰茄增色，美容养颜，增添风味。"杞实枣想和你在一起"——养生与美味兼得。',
    specs:{'规格':'50mlx10瓶/盒','市场售价':'¥198/盒','成分':'枸杞+红枣+黑加仑+玫瑰茄'} },
  { name:'枸杞咖啡', type:'枸杞咖啡类', img:'img_organized/product_bigbarrel.jpg',
    desc:'精选精河枸杞粉与高品质咖啡豆为核心原料。精河枸杞自带18%左右的天然甜度与6.5-8.2g/100g的高活性枸杞多糖；咖啡豆经过严格筛选，确保豆粒饱满、风味纯净，二者从源头实现"天然营养"与"醇厚口感"的双重保障。',
    specs:{'规格':'25克x10/盒','市场售价':'¥128/盒','枸杞多糖':'6.5-8.2g/100g','天然甜度':'18%'} },
];

const rawData = { name:'大桶原浆（核心原料）', type:'原料类 / B2B', img:'img_organized/product_bigbarrel_screen.png',
  desc:'枸杞鲜果经过超声波清洗，消毒灭菌，低温破碎，双道打浆，均质细磨，列管灭菌等几十道工序，最终在无菌环境下罐装进200L无菌铝箔袋。以上所有24款产品均由此枸杞原浆精深加工而成，是公司产品线的核心基础原料。',
  specs:{'规格':'200L无菌铝箔袋','适用客户':'食品企业、品牌方、餐饮等','工艺':'超声波清洗、低温破碎、双道打浆、均质细磨、列管灭菌'} };

function openModal(index) {
  const data = index === -1 ? rawData : productData[index];
  const overlay = document.getElementById('modalOverlay');
  document.getElementById('modalImg').src = data.img;
  document.getElementById('modalType').textContent = data.type;
  document.getElementById('modalName').textContent = data.name;
  document.getElementById('modalDesc').textContent = data.desc;
  let specsHTML = '';
  for (const [k, v] of Object.entries(data.specs)) {
    specsHTML += '<div class="m-spec"><div class="val">' + v + '</div><div class="lbl">' + k + '</div></div>';
  }
  document.getElementById('modalSpecs').innerHTML = specsHTML;
  document.getElementById('modalPrice').textContent = data.specs['市场售价'] || '企业定制';
  overlay.classList.add('active');
  document.body.style.overflow = 'hidden';
}

function closeModal(e) {
  if (e && e.target !== document.getElementById('modalOverlay')) return;
  document.getElementById('modalOverlay').classList.remove('active');
  document.body.style.overflow = '';
}

document.addEventListener('keydown', function(e) { if (e.key === 'Escape') { document.getElementById('modalOverlay').classList.remove('active'); document.body.style.overflow = ''; } });

document.addEventListener('DOMContentLoaded', function() {
  var cards = document.querySelectorAll('#productGrid .product-card');
  cards.forEach(function(card, i) { card.addEventListener('click', function() { openModal(i); }); });
  var rawCard = document.querySelector('#raw-material .product-card');
  if (rawCard) rawCard.addEventListener('click', function() { openModal(-1); });
});
'''

last_script = html.rfind('</script>')
html = html[:last_script] + '\n' + modal_js + '\n</script>' + html[last_script + len('</script>'):]

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

# Verify
cards = html.count('<div class="product-card"')
imgs = html.count('<div class="product-img">')
bodies = html.count('<div class="product-body">')
print(f'cards={cards} imgs={imgs} bodies={bodies} {"OK" if cards==imgs==bodies else "FAIL"}')
print('Done! Click any product to open detail modal.')
