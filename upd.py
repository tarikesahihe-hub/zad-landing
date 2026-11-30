import re
p='index.html'
s=open(p,encoding='utf-8').read()

def card(t,old,new,usd):
    return f'''      <div class="price-card">
        <div>{t}</div>
        <div class="old-price">{old} دج</div>
        <div class="mid-price" style="background:linear-gradient(135deg,#ff416c,#ff4b2b);color:#fff;font-weight:700;padding:6px 14px;border-radius:20px;display:inline-block;text-decoration:none">🔥 خصم 50%</div>
        <div class="amount">{new} دج</div>
        <div class="intl">🌍 {usd}$ خارج الجزائر</div>
      </div>
'''
pricing='<div class="pricing">\n'+''.join([
 card('📱 باقة أندرويد — رخصة واحدة','4000','2000','10'),
 card('📱 باقة أندرويد — رخصتان','6000','3000','20'),
 card('💻 باقة ويندوز — رخصة واحدة','6000','3000','20'),
 card('🎁 الحزمة الشاملة: 1 ويندوز + 1 أندرويد','10000','5000','30'),
])+'    </div>'

n={}
s,n['pricing']=re.subn(r'<div class="pricing">.*?(?=\s*<p style="text-align:center; margin-top:16px; color:#6fcf97;">)',lambda m:pricing,s,flags=re.S)

s,n['hdr']=re.subn(r'<p style="text-align:center; margin-bottom:16px; color:#9fb3d9;">🔥 خصم 50%.*?</p>',
 lambda m:'<p style="text-align:center; margin-bottom:16px; color:#9fb3d9;">⏳ خصم استثنائي 50% لفترة محدودة — رخصة مدى الحياة بدون أي اشتراكات شهرية أو سنوية!</p>',s,flags=re.S)

s=s.replace('عرض الإطلاق — خصمين مع بعض','عرض الإطلاق — خصم 50% لفترة محدودة')

old48='<p style="text-align:center; margin-top:16px; color:#6fcf97;">🎁 48 ساعة تجربة مجانية بالكامل قبل الشراء</p>'
new48='''<div style="text-align:center; margin-top:16px; color:#6fcf97; line-height:2;">
      <div>🎁 48 ساعة تجربة مجانية بالكامل قبل الشراء!</div>
      <div>✅ تثبيت وإعداد البرنامج ومساعدتك عند البداية</div>
      <div>✅ شرح مفصل وطريقة الاستخدام خطوة بخطوة</div>
      <div>🔄 تحديثات مجانية مدى الحياة (∞)</div>
      <div style="margin-top:8px;font-weight:700;">✨ تسيير أسهل ... ربح أكثر!</div>
    </div>'''
n['48']=s.count(old48); s=s.replace(old48,new48)

intro='''🚀 النسخة الجديدة من برنامج ZAD Mobile POS لتسيير المحلات والتجارة! 🔥<br>
هل ما زلت تعتمد على الكراس والحسابات اليدوية وتضيع وقتك في الجرد والأخطاء؟<br>
حان الوقت لتنظيم تجارتك، تسريع المبيعات، ومتابعة محلك بسهولة واحترافية 🇩🇿'''
s,n['intro']=re.subn(r'(<div class="intro">\s*<p>).*?(</p>)',lambda m:m.group(1)+intro+m.group(2),s,count=1,flags=re.S)

feat='''
      <li><strong>🛒 المبيعات:</strong> بيع سريع بالباركود أو يدوياً مع إدارة المرتجعات.</li>
      <li><strong>📦 المخزون:</strong> متابعة دقيقة للكميات والتنبيه عند النفاذ.</li>
      <li><strong>👥 العملاء والموردين:</strong> تسيير حسابات الديون (الكريدي) والتعاملات المالية.</li>
      <li><strong>💰 الصندوق:</strong> متابعة المداخيل والمصاريف وحركة الأموال لحظة بلحظة.</li>
      <li><strong>📲 ربط الموبايل:</strong> مسح المنتجات وإدارة المحل عبر الهاتف.</li>
      <li><strong>👨‍💼 الموظفين:</strong> متابعة الحضور والغياب وتسيير الرواتب.</li>
      <li><strong>📊 التقارير:</strong> تقارير شاملة للأرباح والمبيعات لمساعدتك في اتخاذ القرار.</li>
    '''
s,n['feat']=re.subn(r'(<ul class="features">).*?(</ul>)',lambda m:m.group(1)+feat+m.group(2),s,count=1,flags=re.S)
s=s.replace('💡 ماذا يقدم لك ZAD Mobile POS؟','✨ أهم مميزات البرنامج')

oldsub='<p class="buy-sub">3 خطوات بسيطة، بدون بطاقة بنكية</p>'
newsub='<p class="buy-sub">3 خطوات بسيطة، بدون بطاقة بنكية<br>📩 للتجربة وطلب مفتاح التفعيل: أرسل كلمة «برنامج» في الخاص أو عبر واتساب</p>'
n['sub']=s.count(oldsub); s=s.replace(oldsub,newsub)

assert 'new Date("2026-10-20T23:59:59+01:00")' in s
open(p,'w',encoding='utf-8').write(s)
print(n)
