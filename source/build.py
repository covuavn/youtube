from pathlib import Path
from html import escape
import json, shutil, math

root=Path(__file__).resolve().parent
import sys
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/'dist'
base='https://covuavn.github.io/youtube/'
channel='https://www.youtube.com/@kydaiphongvan'
about='Một góc luyện cờ tướng bằng tiếng Việt: học luật, đọc kỳ phổ, thử giải thế cờ và xem video bình luận.'
name='Kỳ Đài Phong Vân'
nav=[('', 'Trang chủ'),('gioi-thieu/','Giới thiệu'),('blog/','Blog'),('video/','Video'),('faq/','FAQ'),('lien-he/','Liên hệ')]
articles=[
 ('luat-co-tuong','Học luật cờ tướng từ bàn cờ đầu tiên','Căn bản','Bày đủ 32 quân, hiểu cách đi của bảy loại quân và phân biệt chiếu bí với hết nước.'),
 ('doc-ky-pho','Đọc kỳ phổ: từ một dòng chữ đến một nước đi','Kỳ phổ','Đọc lộ, tiến, thoái, bình; bày lại nước đi mà không lẫn góc nhìn hai bên.'),
 ('giai-the-co','Giải thế cờ tướng: tìm nước mở màn có căn cứ','Chiến thuật','Đếm đường thoát của Tướng, tìm nước ép buộc và thử cách phòng thủ tốt nhất trước khi xem đáp án.'),
]
board='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 468 516" aria-hidden="true">'
board+='<defs><linearGradient id="wood" x2="1" y2="1"><stop stop-color="#f2d7a4"/><stop offset=".57" stop-color="#dba66d"/><stop offset="1" stop-color="#b4784e"/></linearGradient><pattern id="w" patternUnits="userSpaceOnUse" width="13" height="29"><path d="M-2 9q7 2 17 0m-17 7q7 1 17 0m-18 8q7 2 19 0" fill="none" stroke="#77352f" stroke-opacity=".12"/></pattern><radialGradient id="piece"><stop stop-color="#f7e0b3"/><stop offset=".83" stop-color="#ecca91"/><stop offset="1" stop-color="#bb8853"/></radialGradient></defs>'
board+='<rect width="468" height="516" rx="11" fill="url(#wood)"/><rect width="468" height="516" rx="11" fill="url(#w)"/><rect x="15" y="15" width="438" height="486" rx="5" fill="none" stroke="#67362a" stroke-width="2"/>'
def xy(c,r): return 42+c*48,42+r*48
def line(c1,r1,c2,r2):
 x,y=xy(c1,r1);X,Y=xy(c2,r2)
 return f'M{x} {y}L{X} {Y}'
board+='<path d="'+''.join(line(0,r,8,r) for r in range(10))+''.join(line(c,0,c,9) if c in (0,8) else line(c,0,c,4)+line(c,5,c,9) for c in range(9))+line(3,0,5,2)+line(5,0,3,2)+line(3,7,5,9)+line(5,7,3,9)+'" stroke="#62352a" stroke-width="1.7" fill="none"/>'
board+='<text x="85" y="266" fill="#6b382d" font-family="Georgia,serif" font-style="italic" font-size="21">Sông Sở</text><text x="303" y="266" fill="#6b382d" font-family="Georgia,serif" font-style="italic" font-size="21">Giới Hán</text>'
for r,row in {0:'XMTSTSTMX',2:'.P.....P.',3:'B.B.B.B.B',6:'B.B.B.B.B',7:'.P.....P.',9:'XMTSTSTMX'}.items():
 for c,k in enumerate(row):
  if k=='.':continue
  if r in (0,9) and c==4:k='Tg'
  elif k=='T':k='Tư'
  if k=='B':k='Tô'
  color='#8b2229' if r>=5 else '#28211d'
  x,y=xy(c,r)
  board+=f'<circle cx="{x+1}" cy="{y+2}" r="17" fill="#623322" opacity=".4"/><circle cx="{x}" cy="{y}" r="16" fill="url(#piece)" stroke="{color}" stroke-width="1.4"/><circle cx="{x}" cy="{y}" r="12.5" fill="none" stroke="{color}" stroke-opacity=".52"/><text x="{x}" y="{y+5}" text-anchor="middle" font-family="Georgia,serif" font-weight="bold" font-size="14" fill="{color}">{k}</text>'
board+='</svg>'
media=[dict(id='5srvYpcmjNg',title='Tìm nước mở màn chiếu bí sau 10 nước',kind='short',note='Thử giải ba nước đầu trước khi xem đáp án.',thumb='frame0.jpg')]
source_media=root/'media.json'
if source_media.is_file():
 for x in json.loads(source_media.read_text()):
  if x['id'] not in {v['id'] for v in media}: media.append(x)
def render(path,label,title,desc,content,kind='WebPage',home=False):
 url=base+path; topic='Trang chủ' if home else label
 active=path.split('/')[0]+'/' if path else ''
 def menu():
  return ''.join(f'<a href="/youtube/{p}"'+(' aria-current="page"' if p==active else '')+f'>{n}</a>' for p,n in nav)
 def site_link(p,t):return f'<a href="/youtube/{p}">{t}</a>'
 schema={'@context':'https://schema.org','@type':kind,'name':title,'description':desc,'url':url,'inLanguage':'vi'}
 if kind=='BlogPosting': schema.update(headline=title,author={'@type':'Organization','name':name,'url':base},mainEntityOfPage=url)
 fulltitle=title+' | '+name
 og=f'<meta property="og:image" content="{base}assets/share.png"><meta name="twitter:card" content="summary_large_image">' if (root/'theme/share.png').is_file() else ''
 page=f"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(fulltitle)}</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="{url}">
<meta name="google-site-verification" content="NsTpOoINXP9aqogsW4pWpwzc8DtwzveRfKB3KuEST0E">
<meta name="theme-color" content="#291513"><meta property="og:title" content="{escape(fulltitle)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:site_name" content="{name}"><meta property="og:type" content="{'article' if kind=='BlogPosting' else 'website'}"><meta property="og:locale" content="vi_VN">{og}
<link rel="icon" href="/youtube/assets/seal.svg" type="image/svg+xml"><link rel="stylesheet" href="/youtube/assets/site.css"><script src="/youtube/assets/site.js" defer></script>
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False).replace('<',chr(92)+'u003c')}</script></head>
<body><a class="skip" href="#main">Đến nội dung</a>
<header class="masthead"><div class="wrap"><a class="brand" href="/youtube/"><span class="seal" aria-hidden="true">炮</span>{name}</a><button id="menu-toggle" type="button" class="menubtn" aria-controls="primary" aria-expanded="false" hidden>Menu</button><nav id="primary" class="primary" aria-label="Menu chính">{menu()}</nav></div></header>
<main id="main">{content}</main>
<footer class="footer"><div class="wrap"><div class="footer-grid"><div><p class="eyebrow">Sổ tay bên bàn cờ</p><h2>{name}</h2><p>{about}</p></div><nav aria-label="Tìm trên website"><p class="eyebrow">Khám phá</p><ul>{''.join('<li>'+site_link(p,n)+'</li>' for p,n in nav[1:])}</ul></nav><nav aria-label="Kênh và chính sách"><p class="eyebrow">Kết nối</p><ul><li><a href="{channel}">YouTube Cờ Tướng</a></li><li><a href="https://covuavn.github.io/video/">Website Cờ Vua 3D</a></li><li>{site_link('bao-mat/','Bảo mật')}</li><li>{site_link('dieu-khoan/','Điều khoản')}</li></ul></nav></div><div class="legal">Kỳ Đài Phong Vân · Cờ tướng bằng tiếng Việt</div></div></footer>
</body></html>"""
 p=out/path/'index.html';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(page,encoding='utf-8')
def head(k,t,d):
 return f'<header class="pagehead wrap"><p class="eyebrow">{k}</p><h1>{t}</h1><p class="lead">{d}</p></header>'
def rows():
 return '<div class="rows">'+''.join(f'<a class="story-row" href="/youtube/blog/{slug}/"><span class="num">0{i}</span><h3>{title}</h3><p>{desc}</p><span class="arr" aria-hidden="true">↗</span></a>' for i,(slug,title,tag,desc) in enumerate(articles,1))+'</div>'
def player(v,heading=True):
 y=channel if v is None else 'https://www.youtube.com/'+('shorts/' if v['kind']=='short' else 'watch?v=')+v['id']
 thumb='/youtube/assets/board.svg' if not heading else ('https://i.ytimg.com/vi/'+v['id']+'/'+v.get('thumb','hqdefault.jpg'))
 title=escape(v['title']);cls=' short' if v['kind']=='short' else ''
 return f'<article class="media-card"><div class="media-face{cls}"><img alt="" loading="lazy" width="468" height="516" src="{thumb}" referrerpolicy="no-referrer"><button hidden class="play" data-video="{v["id"]}" data-title="{title}" aria-label="Phát: {title}">▶ Phát video</button></div>'+ (f'<h3>{title}</h3>' if heading else '')+ f'<p class="note">{escape(v.get("note",""))}</p><a href="{y}">Mở trên YouTube</a></article>'
out.mkdir(exist_ok=True);(out/'assets').mkdir(exist_ok=True)
for ext in ('site.css','site.js','share.png'):
 p=root/'theme'/ext
 if p.exists():shutil.copyfile(p,out/'assets'/ext)
(out/'assets'/'board.svg').write_text(board,encoding='utf-8')
(out/'assets'/'seal.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="29" fill="#8e242b" stroke="#edbb80" stroke-width="4"/><path fill="none" stroke="#f1d4a2" stroke-width="4" d="M17 19h30v26H17zm15 0v26m-15-13h30"/><circle cx="32" cy="32" r="4" fill="#f1d4a2"/></svg>')
home=f"""
<section class="hero"><div class="wrap hero-grid"><div><p class="eyebrow">Kỳ Đài Phong Vân · Cờ Tướng</p><h1>Khoan xem<br><em>lời giải.</em></h1><p class="lead">Dừng ở thế cờ đầu. Tìm một nước cho mình, thử cách đối phương chống đỡ, rồi mới xem lời bình.</p><div class="actions"><a class="cta" href="#the-co">Thử thế cờ</a><a class="text-link" href="/youtube/blog/luat-co-tuong/">Mới chơi? Học luật →</a></div></div><figure class="plate"><img src="/youtube/assets/board.svg" alt="Bàn cờ tướng khai cuộc, quân Đỏ ở dưới" width="468" height="516" fetchpriority="high"><figcaption><span>BẢN ĐỒ BÀN CỜ</span><span>01 / THẾ KHAI CUỘC</span></figcaption></figure></div></section>
<section class="band ink-band" id="the-co"><div class="wrap scales"><div><p class="eyebrow">Thử thách 01 · Cổ phổ</p><h2>Tìm nước mở màn chiếu bí sau 10 nước</h2><p>Thế đố xuất hiện ở đầu clip. Đếm ô thoát của Tướng trước, rồi kiểm tra đối phương có thể chặn đường chiếu hoặc bắt quân chiếu ra sao.</p><p>Chưa cần giải cả chuỗi. Thử tính ba nước đầu và tự hỏi: nếu bên kia không đi theo ý mình thì sao?</p><a class="text-link" href="/youtube/blog/giai-the-co/">Đọc phương pháp giải thế →</a></div>{player(media[0],False)}</div></section>
<section class="band"><div class="wrap"><header class="section-head"><p class="eyebrow">Blog Kỳ Đài</p><h2>Từ cách đi quân đến cách tính nước</h2><p>Ba điểm bắt đầu cho ba việc khác nhau: học luật, theo dõi kỳ phổ, tự giải một thế cờ.</p></header>{rows()}</div></section>
<section class="band ruled"><div class="wrap scales"><div><p class="eyebrow">Thư viện</p><h2>Xem chậm hơn một nước.</h2></div><div><p>Khi xem bình luận, thử dừng trước nước quyết định. Tự chọn một nước, xem tiếp câu trả lời rồi so hai cách tính.</p><a class="cta" href="/youtube/video/">Mở thư viện video</a></div></div></section>"""
render('','Trang chủ','Cờ Tướng: thế cờ, cổ phổ và kỳ phổ',about,home,home=True)
render('blog/','Blog','Blog Cờ Tướng', 'Học luật cờ tướng, đọc ký hiệu kỳ phổ và thử giải thế cờ với bài hướng dẫn tiếng Việt.',head('Sổ tay','Blog Cờ Tướng','Một bài, một kỹ năng. Chọn nội dung bạn muốn đem thẳng ra bàn cờ.')+'<div class="wrap media-main">'+rows()+'</div>')
for slug,title,tag,desc in articles:
 p=root/'manuscript'/f'{slug}.html'
 assert p.is_file(),p
 body=p.read_text(encoding='utf-8').replace('href="../../video/"','href="/youtube/video/"')
 render('blog/'+slug+'/','Blog',title,desc,head(tag,title,desc)+f'<article class="wrap reader"><p class="crumb"><a href="/youtube/blog/">← Blog Cờ Tướng</a></p>{body}</article>','BlogPosting')
longs=[v for v in media if v['kind']=='long'];shorts=[v for v in media if v['kind']=='short']
def gallery(vs):return '<div class="media-grid">'+''.join(player(v) for v in vs)+'</div>'
vbody=head('Thư viện','Video Cờ Tướng','Cổ phổ và thế cờ minh họa bằng video. Bấm phát để tải trình phát; có link mở trực tiếp trên YouTube.')
vbody+='<div class="wrap media-main">'
if longs:vbody+=f'<section class="band feature-video"><h2>Ván dài và bình luận</h2>{gallery(longs)}</section>'
vbody+=f'<section class="band"><h2>Thế cờ giải nhanh</h2>{gallery(shorts)}</section><section class="band ruled"><h2>Đọc trước khi xem</h2>{rows()}</section><p><a class="cta" href="{channel}">Xem toàn bộ video trên YouTube</a></p></div>'
render('video/','Video','Video Cờ Tướng và giải thế cờ', 'Xem video thế cờ, cổ phổ và bài học cờ tướng trên Kỳ Đài Phong Vân.',vbody,'CollectionPage')
info={
 'gioi-thieu/':('Giới thiệu','Một góc học cờ tướng có thể thực hành ngay.',f'''<h2>Vì sao có Kỳ Đài Phong Vân?</h2><p>Nhiều người xem được một nước đẹp, nhưng tới thế tương tự lại không biết nhìn từ đâu. Kỳ Đài Phong Vân sắp xếp nội dung quanh thói quen ngược lại: tự chọn nước trước, xem lời giải sau và kiểm tra cách chống đỡ.</p><h2>Bắt đầu ở đâu?</h2><p>Nếu chưa thuộc quân, bắt đầu từ <a href="/youtube/blog/luat-co-tuong/">luật và cách bày bàn</a>. Nếu xem bình luận hay lạc mất thế cờ, học cách đọc kỳ phổ trước khi theo một ván dài.</p><h2>Cách chúng tôi ghi nguồn</h2><p>Bài luật dẫn tài liệu WXF; thế minh họa được tách khỏi dữ kiện ván thực tế. Không coi một biến được trình bày là duy nhất nếu chưa kiểm được các cách phòng thủ khác. Có thể đối chiếu các clip ở <a href="{channel}">kênh YouTube Kỳ Đài Phong Vân</a>.</p>'''),
 'lien-he/':('Liên hệ','Góp ý về một thế cờ, nước đi hoặc video.',f'''<h2>Gửi góp ý qua YouTube</h2><p>Để sửa đúng chỗ, hãy ghi tên video hoặc đường dẫn, mốc phút:giây và phương án bạn muốn đối chiếu. Nếu góp ý về kỳ phổ, ghi rõ bên đi, cách đánh số lộ và nước trước đó.</p><p><a class="cta" href="{channel}">Mở YouTube Kỳ Đài Phong Vân</a></p><p>Bình luận YouTube có thể hiển thị công khai. Đừng gửi số điện thoại, địa chỉ, mật khẩu hay thông tin riêng tư ở đó.</p>'''),
 'bao-mat/':('Bảo mật','Website phục vụ nội dung tĩnh, không yêu cầu tạo tài khoản.',f'''<h2>Khi chỉ đọc website</h2><p>Các trang ở đây không có biểu mẫu, tài khoản, trình theo dõi do website cài hoặc cookie do mã của website đặt. GitHub Pages là nơi phục vụ các tệp; nhà cung cấp hạ tầng có thể xử lý dữ liệu kết nối theo chính sách của họ.</p><h2>Khi xem video</h2><p>Trang Video có thể tải ảnh bìa từ máy chủ YouTube. Trình phát chỉ tải sau khi bạn bấm phát; lúc đó trình duyệt kết nối thêm với YouTube để xem video. Nếu mở link ngoài, nền tảng đích có thể áp dụng chính sách và tùy chọn riêng. Đọc <a href="https://policies.google.com/privacy?hl=vi">chính sách quyền riêng tư của Google</a> để biết cách YouTube xử lý thông tin.</p><h2>Khi góp ý</h2><p>Đừng đưa dữ liệu cá nhân vào bình luận công khai. Xem <a href="/youtube/lien-he/">cách gửi phản hồi</a>.</p>'''),
 'dieu-khoan/':('Điều khoản','Phạm vi sử dụng nội dung và video bên ngoài.',f'''<h2>Nội dung dùng để học và luyện cờ</h2><p>Bài viết, sơ đồ và ví dụ giải thích cách đọc bàn cờ hoặc luyện quyết định. Với tranh chấp trong giải đấu, áp dụng điều lệ giải và quyết định của trọng tài, không dùng bài luyện thay điều lệ.</p><h2>Chia sẻ nội dung</h2><p>Có thể chia sẻ đường dẫn bài hoặc video. Không suy ra quyền sao chép hoặc tái xuất bản từ việc một tài liệu hay clip được nhúng và xem công khai. Hãy xem thông tin bản quyền ở nguồn gốc trước khi sử dụng lại.</p><h2>Nếu gặp lỗi</h2><p>Hãy <a href="/youtube/lien-he/">gửi đường dẫn và mô tả chỗ sai</a> để đối chiếu. Trang có thể cập nhật khi sửa ký hiệu, chú thích hoặc đường dẫn bị hỏng.</p>'''),
}
for path,(title,desc,body) in info.items():render(path,title,title,desc,head('Kỳ Đài Phong Vân',title,desc)+'<div class="wrap reader">'+body+'</div>')
faq=[
 ('Mới tập thì học quân nào trước?','Bắt đầu với Xe, rồi đối chiếu cách đi và bắt của Pháo. Tiếp theo thử vài hướng của Mã có và không có quân cản chân. Xem <a href="/youtube/blog/luat-co-tuong/">bài luật và cách bày quân</a>.'),
 ('Cờ tướng đặt quân vào ô hay giao điểm?','Đặt quân lên giao điểm. Bàn có 9 đường dọc, 10 đường ngang; phần giữa là sông.'),
 ('Pháo có cần ngòi khi chỉ di chuyển không?','Không. Pháo đi ngang hoặc dọc trên đường trống nếu không bắt. Để bắt quân, giữa Pháo và đích phải có đúng một quân làm ngòi.'),
 ('Hết nước nhưng không bị chiếu thì hòa không?','Không theo luật WXF. Bên tới lượt nhưng không có nước hợp lệ bị xử thua, kể cả Tướng không đang bị chiếu.'),
 ('Làm sao luyện những thế có nhiều nước?','Đếm nước thoát của Tướng, tính một nước ép buộc và đổi vai để tìm nước chống đỡ tốt nhất. Xem <a href="/youtube/blog/giai-the-co/">quy trình giải thế cờ</a>.'),
 ('Vì sao trình phát không tự tải?','Trình phát chỉ kết nối YouTube khi bạn bấm phát. Nếu không mở được, dùng link mở trực tiếp nằm dưới video.'),
]
render('faq/','FAQ','Câu hỏi thường gặp về Cờ Tướng','Cách bày bàn, dùng Pháo, phân biệt hết nước với hòa và xem video luyện cờ.',head('Hỏi đáp','Câu hỏi thường gặp','Trả lời ngắn cho những chỗ dễ nhầm trước lúc đánh ván đầu.')+'<div class="wrap reader faq">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)+'</div>')
paths=sorted(str(p.parent.relative_to(out)).replace('.','').strip('/') for p in out.rglob('index.html'))
(out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{base+(p+"/" if p else "")}</loc></url>\n' for p in paths)+'</urlset>\n')
(out/'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+base+'sitemap.xml\n')
(out/'.nojekyll').write_text('')
(out/'README.md').write_text(f'# Kỳ Đài Phong Vân · Cờ Tướng\n\nTrang chính: {base}\n\nGitHub Pages phục vụ HTML tĩnh. Giữ nguyên tiền tố `/youtube/` và Google Search Console. Giao diện dùng chung CSS/JS, video chỉ tải trình phát khi bấm. Nguồn duy trì ở `source/`. Chạy `python3 source/build.py .` tại gốc repo để dựng lại HTML, sitemap và tệp dùng chung; rồi kiểm QA trước khi đẩy.\n\nNguồn luật: [World Xiangqi Federation](https://www.wxf-xiangqi.org/images/wxf-rules/2018_World_XiangQi_Rules_English2018.pdf).\n')
print('Generated',len(paths),'pages;',len(media),'videos')
