# Her Eyes ASCII animation for Deepak (no code panel, no title text)
# Install pygame (copy-paste in PowerShell):
#   & 'C:\Users\dell\AppData\Local\Python\pythoncore-3.15-64\python.exe' -m pip install pygame
# Save this file as her_eyes_ascii_live.py  (NOT .txt), then press Run in VS Code.
# Animation auto-starts after 3 seconds (no SPACE). Record: Win + Alt + R.
# R = replay, F = fullscreen, ESC = close.
import base64, zlib, random
import pygame

TITLE = ""
TITLE2 = ""
COLS, ROWS = 76, 26
CHARS = "=:-.::*********###################%%%=+%%%####################********-.=-.:=:-.::*********###################%%%*=%%#####################*********..=..=:-::=#********####################%%#=%%%####################*********-.::.-.-.:*********#####################%%*=%#*####################*********+::..::-.=*********######################%++%=-=##################***********=:-..=:.****############################%-#%*+*##################************-:=:=.-=::.:::--=++***################%+=%#%%%####################**++=-:.....:*-.--=++==-:.......::-=++*###%######=#%%################*++=-::.......:-=++=+.:#%%%%%%####*+=--:.......:-=+###%=*%#%%#########*+=-::......::-=+**#######:-+%##########***####*++=-:....:*#*+%##%%########=.....:--++**###%%%########=-*####***************#####*++=-+#+###%%%#######*::-=+**********+*****######==#*+++*****++++==++**#****##***#+*############**+**#******=----::---=++****:**++*#**=--++.::..:::=+*#******++##=::.:-*###******+***+=:::..:-:=%*=--+==*+***====-+#@%+:=-:..-::#++##****+**=.......*#*****++**+*@+:=-:::==:%%%%+::=*#***+=:=%%%%%+:=-=--=:-%%%*##******=.......*#******###@%%#.-==--=::@%%%#:-+**#****+==*%%%%=---=-:=@%@%#+*##*****-.....+##******+*%%@@%*------=@%@#=-+************==+*#%*====+#*++++**##*****+....-%##******++=====++====+#*+==+*****************+==+++++++++****#*******+-:::=###******#****++=========+*********************************##*******+=--::::-=*******##**********************************#########*######*****=--::::::::::-+****###**************************###**************#*##******-::--:::--::::::+****#######*###########*******########*********#######****+::--::::--::::::-*****####################*****########################****=-:--::-::-:::::-:+*****####################***##########%%%%%##########****=::::-::-:-:::::::+*****#####################**########%%%%%%%%##########**##+-::-:::-:::::-==*****##############################%%%%%%%%%%%#########**##+=-::-::::::::++=****########################"
DATA = "c-p0z%X1Xf9>+7?=bV1d3{**#B65oYDM}CmB$Y%SRwQs0kqe5Ci=rZ;UMWQUClV4ec|igRAmNSv0e6!P8y4BHVZ(xr8#XT7u*vFvey7jO^h^e@>MlNYx=;7{J-+AHr_b~x+P@q4-rY!fcYPh)HOjlAyuzJwr0$es-OTO9nA_!qHZjfIsgVZF++9rgTe%3O=(i+Lzo()8o#WqapIl3W-&&4)zMocc-EN(S%Q4E@Q2Td$-@lX4256&|f7kehyRr6f8Q;4}-%X>`P0g{KGv>zM!`vW-7n26U%@*9s2ydayEi|%o5E*sb9v8#g_FC;eOMQG|s>e54(khl#c|^^q8(Q>G{>{YrR+~Vpo3Zw;QBT)G<zLfYVb*9p%k^1oRJr<m%vEA|5wpbJ%(X_s>u7Twjjl_cq495&OW_UMC#1pk#bbh2cCXfWRy_ImBS-!?QnR$Pk@jcNY*uukj;?WxPTsFZt1Dc)qI|)-!u^*S-^``Om`gm1V4lV08mSNnSDN^>MlrmKM&uM+rM_m-F3VfyB!Ayx8<!W61ka8upF`BZWt+PYs>>xnrz<>fRvYxXLT$}(K7(%4Jg?KSQPbEFF1~;Z8Rh~pRJr&Zrpcq3nH-larRXwimqm_?%DY@Fv|XaT)O3F<dlzdg_MgQl@z!E@xkPzXMrhk<p0#Q17p7USrqOH$%`VV4#j`o3fiaWV$a9_=0`vbcStAXEsT>z_T%^V>ver&hAJZI9+Z>F<uk-g!alJZzvWe%%BKf=s(Le|lt(v5krdaEzL?>$NT+#UFsI7CvIgtkb1lK0eZ=C0JTw3K9#(8g!q45~c?HJ?6ih&xVUdONpdJI2f#FJ;7XApus6ZB8mHVw|@IBzM2lO^Kh{W!^Ui5B6c^f}JE`|{%^>fkF`#8_)wyn@6|9+D4vjYry(Ty5^u(nJ-}2QAJ?zUVi``6zmfqS*+~<VZ1uK#in<szk=GaIHdJR(MZTl=6p_Qp2|OecNg|_X@-Ks$j1YGe*XuX@!_Zh%+M%gi*&>4y!4?$UU4upL0;vqpElQ{!#3WHrW*_Xjh>xBi0r47$%ot^cY4DiE)@*hS5Y~uaJ8U@~M!^2<z4ewK2jN(P5N4M$@cDDt4Uj4O8Q1iLuHMzN-w@NK8hg2N^qvjX~@VqURt!2C+4WmV@}NGDJ*6^bZl^S?1$x68LAC5B!;7o1f%GuGG~C>&qy<(J~x!?P#MGR*!6KV$Rlx^$<3P(0eG<#NiigEV?n4LG-YFfm|bAiCf}F6PuIR!Cpp+-L&Sz`lKeX?++$&e=$5mJi<VZe(w7PPQxkq37f*nMI^TW6#UGbo<_@l>a3rb2GDANI0w-33~>v@TOdA@%}J!sazFDFWE!TS)5e~kb!7Ke=PWU21Zn`=8O%*Tw)<&Mqsh<I(kb-#3EL-$=_Gz!tmdT6B@KjA_&rVgi_KT^PE3_E4(l^9Y5=|ZiTkv(aRPpT<Jdih{iE;|9Dy(3F#MZq!e=?EeTU%-ID&p(Vdp3u<5=wdK+GqY%b&>cG<DF=dSK%sALhwa>v+iOBQ;*E)wY{Qn?rv#f6Py$PoVn`)YEb1<rvx=#TN0ZBQB1^Hm=C>8T}cd;v7OnKI#j5zvLN{ujDQHXF8m4x`;k9|NjB5SzW$l++l2d3Wqp8NZ)?g2YcaN`uFf0?xyzph^vpf+$Aj<^hrOy_Q1Qa7xuxw7<Z8N5PXWC&uPDeZ{WWIV{MBbbrMHIpQ)3Lmv}$7@kZAELF+Hh#TyY%q<2FfbJRy|>_XQ*f!f=R)_Zv8y-WXI*4=&V-}k4+KWOu}c12I|V|6^vy+@qxa{U18%knjSw7vB2#Kv3L?+&!z8HK^tC<-_8JD^>8-X@;sO*{viSQpw^FE(?&m35($b)*{|w#j%j>cy7C{GQYB0LLH09R4yAjuSJ7{&S3<!`2-8o4G*iIivhJdoR~(#CH4vH<#~any6lE?WEnt^={fu=5;H3Ux}-oefp-r2klGD?bPJvNENmkudOo-On13ldMk;eol&5Bc`x*l_q*h<5B(0H^&wZ6w6+G`=X?+K%)R~&u6L7j2e#YMXhX4>t}B<zYhYCzMJq$Uup%|ytF+6F(XVQ)SMcs!8LPsoz$>iLL9&i98{*Kk<Ff-jdSC~6yyI$6{N1A_@8SC%=l7`7d#pY8_}yPa>Cm=lm)(~bdv7&f_GRyIyn{S?po44eu%Q_0b!i;gc*8JUX$oyCio{EN%bDv}wb3h-*S4~#3#(FHSYy0`<hKFZp#$x@<0#z0d$5=N)E=I}_pMGc*EV)rx4p!_ooijJm0N<qyvbOxvl>>yEAUbjhD-3D;6F%o!Ek@bT9hzXOG?ID7I<yT17rT-#xcJ1W+@K0P_td+yWQ4pZ2jFQ=lkS&Uyhlh`{;F_cfum1-`<~?`;5Jx#Y;U!dOLK{w}oqO@(iyl7ZdR-{+GkDVwx_|#G9x>h&CqCUJxlSA@(JlzZ80HuNdE7S&z3Yd2eC9yU=Spxrr`&>>SB6pBQ;Y{>gbZSCQ`FdIxp5iCTVx8hyQ7Dy_oC3V7LS76ePFt#YagrBt<*Q{A?d<7M={9BA{J%qy&gH_D}SQ#lDcN`c>#J)dS5$Qn0~uX*&MRrZ)QWS)AOSH7A@r+H<<d7jOAYIL44!2Q`cS(|pjPR@Iniw<gS6Z3+<B7SYWueo@arD?J>P(E%7C2FjUc1vkr3VrY8kXm!`zAo_=(?s&_h;^Z-82IR+-f{ZuvukjyKZ5;sjn3A_-l}fo(#e?3%>BkBH0#qiT!+22rBZ24634624UDiR41%>htLsX|bbT?7HYS1IjP9Lf(J2(a*6wcd-V5UIfhB@aWyiFvEf3fa(5eU2)dSYz2fQaAFy=vS%zn3~?{@WSpGoGVlXZf4y^YlUdh%Y!dbE}~UlYgCYGPbX?bDhytTQ%V>Ti9T#2e!<*vwwNlll`o^>{Ns_){Ob{lXEq7x>uLTRj%h)UEsaZSLPr-rK0Vo>bQJP<8RUxJozlux@OVIl<rC#NX@2|C9NrmPI4;A?Kese-F71DueS<WF9J$KJ-)q@xy{2J&XhMkoP0dCe<-^fA9%>=;r$U%uhqSqM^jog9hDb*hSo3%zYQX`?^!<H<FLHowem{VwU$?pUpdazwdYN+>f0<c{kcU41M3jw{HI-@B7c)zUmWKe+S)KCpmxM-gEoh`>DzYPU{0Mk3-pbgB^oC^QE)@t@HOtC`G}eD2yKIu>8m~<wphMS`DgX(LwPM_4)|Ab`0(J@U45#H^pnj?}znx^|Ry6t{-suedO}}%-O5QoB2BdXJCLnA=|fRdvw_c|7iD^vHni>9$Y&H?0eXQ#&#e2wI#OgQFl#1583Y;G-1ydn;)G$vHMHrM-QOW;~*|S_JZ<bG<u9akG&=exwcKws`Rl@`Z4R-0CBV5we}k0P3&A8ck}X%L-PJQ$5F>Oc7K}P|DDS>AMfeRkN8ufk^SwJVFoSL-x{%?&p0icF#RnUXhGi2V2#KO`9b*)boj#)jKiH5TJ%+EQ>8x&elnB>IeVG?=frF0sF_yx<?XmwE&OIvqSHu5?Kk~!j@<8Alhd^orcQobZ7lX;U8RzQVFgW|c)Iw6`g(#cPvqS8nR;70ZlEZA6>ZW=&gQV2`;5AO_xo8_V|y0)-|n^F*VT9}k=1J4()f*NH22LV|9zm5q>6bKqcvh(#eR2Uts1Ak{`6G(Cz{kihwNB8s(m_Z3%bOZqV$i`j<JUr%h}HJytw{e%o*4>)$e8F_8V&c`(xwxxTbG%_PbOgX*khvPg2F?IftJ-=Yyzxo;B+)H28~p0a|xnaL0{(r3{q<tzo<>p68itwmng!F@_cdEpYKRlKVEB`@Y@yZ8-PMIGjS8sob~DMize)mN}SeAQp7}+j*id@cZX!sMS+nr%%!3DcV@%xOVQ2(T2A4lzj$c{HN@#<U9HWo{@}LPt~dUom@=NI^KM~NtK5GCN4Ow>i?T$|2fPwPz-16ck~yLhV}m)<lDRazmYLxi3MFH`(G*a7K%Y(f%n})L6sNK$AUf!o}=Mdl@^qa7fOM*P>#Gy#lVyQbY?77+nK-VmbCtlr1gI=Nib83J*UzC038+5-2"
START_DELAY, FORM_TIME = 3.0, 7.0
W, H = 540, 960

def load_cells():
    raw = zlib.decompress(base64.b85decode(DATA))
    cells = []
    for i in range(COLS * ROWS):
        r4, g4, b4, rank = raw[i*4:(i+1)*4]
        cells.append((i % COLS, i // COLS, CHARS[i],
                      (r4*17, g4*17, b4*17), rank/255.0))
    return cells

CELLS = load_cells()
_cache = {}

def glyph(font, ch, color):
    key = (ch, color)
    if key not in _cache:
        _cache[key] = font.render(ch, True, color)
    return _cache[key]

def draw_frame(surf, t):
    surf.fill((5, 5, 8))
    scale = min(surf.get_width()/W, surf.get_height()/H)
    ox = (surf.get_width() - W*scale)/2
    oy = (surf.get_height() - H*scale)/2
    def P(x, y): return (ox + x*scale, oy + y*scale)
    title_font = pygame.font.SysFont("georgia,serif", max(14, int(30*scale)), bold=True)
    for i, line in enumerate([TITLE, TITLE2]):
        if line:
            s = title_font.render(line, True, (255, 240, 220))
            surf.blit(s, P((W - s.get_width()/scale)/2, 46 + i*40))
    cell_w = 500.0 / COLS
    cell_h = cell_w * 13.0 / 8.0
    art_h = cell_h * ROWS
    top = 170 + max(0, (640 - art_h)/2)
    font = pygame.font.SysFont("consolas,couriernew,monospace",
                               max(8, int(cell_h*scale*0.98)), bold=True)
    prog = max(0.0, min(1.0, (t - START_DELAY) / FORM_TIME))
    rng = random.Random(7)
    for (x, y, ch, color, rank) in CELLS:
        if rank > prog:
            continue
        fresh = prog - rank < 0.012
        col = (255, 255, 255) if fresh else color
        g = glyph(font, ch, col)
        px, py = P(20 + x*cell_w, top + y*cell_h)
        surf.blit(g, (px + (cell_w*scale - g.get_width())/2, py))

def main():
    pygame.init()
    info = pygame.display.Info()
    win_h = min(info.current_h - 60, 960)
    screen = pygame.display.set_mode((int(win_h*9/16), win_h), pygame.RESIZABLE)
    pygame.display.set_caption("Her Eyes ASCII")
    clock = pygame.time.Clock()
    start = pygame.time.get_ticks() / 1000.0
    running = True
    while running:
        t = pygame.time.get_ticks()/1000.0 - start
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    start = pygame.time.get_ticks()/1000.0 - START_DELAY + 1.0
                    _cache.clear()
                elif event.key == pygame.K_f:
                    pygame.display.toggle_fullscreen()
        draw_frame(screen, t)
        pygame.display.flip()
        clock.tick(30)
    pygame.quit()

if __name__ == "__main__":
    main()
