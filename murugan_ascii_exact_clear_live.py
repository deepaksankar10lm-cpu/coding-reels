# Murugan ASCII EXACT-CLEAR fly-in animation for Deepak (no code panel, no title)
# Same fly-in timing/order/background as the exact version, but a denser
# 180x320 glyph grid sampled from the reference: sharper silhouette, brighter
# gold vel/necklaces/vibhuti, clearer dhoti folds, trails fade out fully.
# Install pygame (copy-paste in PowerShell):
#   & 'C:\Users\dell\AppData\Local\Python\pythoncore-3.15-64\python.exe' -m pip install pygame
# Save this file as murugan_ascii_exact_clear_live.py  (NOT .txt), then Run in VS Code.
# Screen starts BLACK/empty, animation auto-starts after 3 seconds (no SPACE).
# Window opens smaller (80% screen height). F = fullscreen for recording. Record: Win + Alt + R.
# R = replay, F = fullscreen, ESC = close.
import base64, math, random, zlib
import pygame

START_DELAY = 3.0
FORM_TIME = 7.0
W, H = 540, 960
COLS, ROWS = 180, 320
BG = (217, 107, 42)
GLYPHS = '@%#*+=:-.'
DATA = (
'c-qvxd0bQ1*6<(ZF(wQGiqc9DtPuhP2&7d|5s*PfwIb+!AP@*)5J>VtuX4d6mWx!W3O<VBMXN&9I$LioYHJn2d8h~oq9TF=#VYj4'
'n|t29&ybvR60G<4+&_Nr`Lq~9hVR*Dowe6md#$w*<evz#8bSVnApeC7{0-??iS)%H?Xk$!B;==s$fXRVZ6@-|Oyq(PIX4UWXB6_!'
'S;+BV<j_3i(5J``eB`tja)O6^=YxDV9Xa_qa_}?cpb$A2fE@Hk4tgL5Bam-DL%tOv-v%Jx`Xk@^A>aBU-|~@fxyZLkNYiIXQvlNB'
'j~wtvn*5L^U*v!va=;g9@<9&xAWhy#6AwASM-F%+2Y5)6J8}U0=ZZ9iBl|x^_WL9I{gC~>$bKK>8zHjK7uoBJ?DIkP`XKxH$bN5R'
'zZbHPkL>eC_IV-udB}bbWWPJIkB97YNA`1({jSJ2eB>K1WUn`}7yRTQd%Tc;cp=}oBYWMEZ>A%AU66mcBmV#|3qdwaA1#>tOR@j{'
'q>p}yVSc;7>c8VB|97bM7nz^@?Q^&F3nmvVa4DZ_S2TBG_MAycvp=p7n9KawMKg>td{`ON4VLq568IA$rx>|gGk7cp*M`BhHke@z'
'eln(mpH>DltiVskbnugH%4IXAga5$G#xdNi^`}|sO=BB;!e&fkGhEpWH<sZiEXFhzc)*wn9)Q=3W4MlEOk*-!nT)C97*m;gQ^5mE'
'hO>={GuzOar8mjibP~&mGtSUu9K(4WWAZoy4%5(u$>1;<&P>L~OvXg;tEGX9C4&RrWy$#1Qg5QA{#0{@vjt;{Ipbps#>Zxik1QA;'
'nKPWs4V^5&PsU{MpBcl^!eEjGW0E;zBKXhDaFQAL$#67fOfY3kG-24A>)V?#>`fWAW_s3U1~#U84kipc6NZh6o)!43F=M<j!^VhV'
'ZOpJTV%QootPB|}Qv;TX9?O_vX{^UGVla*LER6J6h76`5!`zTzYN*FDU@#3B7T`a9hPeU5OrK$Dz%bEg80#~Pz%zObQ$2=>9>Yja'
'&j|cvFbwtd4D}cWdJIDb!+^oi*JJ22^z<1FJ%*khg8~0#Fakrv_+DO9U7X>;;ktWydAU0~JHmrAb?Q_P5APrk@UIts1Yw8wRQx&c'
'4}2?^a_|C!g98KM>%1rjcqs>a1$e`Znedn~-2;9jc#4C63<-t@zX|-=W2(z!7Z1-M9{6PR_<xW&*w2fPeKB|wm*<W>Rx^8px1r45'
'6y_irvo<x4i!p0X7kw$pjJ{#|bc`B)qdU(XFk^3pFC_-h0~}Ma13q*|KN&Fl63mW{@P#hmAeg~JPn;P(4L{8r9-i**;Mb|>2#n1f'
'h%#eugD*utna(_82K*?<OJepQnBn1q9q416IWUk5&UEr*NAdxnZO~J2cE``uW%A_7_!&>dP6_>bcQrGW8ZzTjfPTGtR5<uE#2Yx+'
'XX!YIXGwo1J{vG|bubg}`Tr$zFwfZ;@Jz<#!O_Ns@(GX`@?r;_*_i{L<Y+#R!VRCpp2wKgC(5Oejm1oQ4e@{j-^mM%{}W~?Q)=YN'
'm}sFdorED_ZzY&HV=z0zx1n$1aB&quW9HxootHyqMo$hf!%xIT*wI<*LOE(5^ec!zMUWD=5{D!L=n&yjLXsHb{qQvuQPTW{Lx08*'
'FfYWJC+TE%d=E26H#0HTRA%@jI*ve_a<RuB#OypKGY#;A#+XA~AUZRb&P@3$xH)+|4W9Y~xMMJDT~$mr;3;$d1Iz>r_!kZ)I+Xb6'
'5_0a&gNh1&;h4<WMbN>FjWaJ^bGK-NX=y$>GwH6@=r<HgeHW@xIO+)j|1(9SX-<OrSo_{VFBOe>l1}DHf5ObcFFP1vIF=YQHoov1'
'I5;y8qee#>9nMMbV^*VRM&8j8pHto|K)Ro#F>}>}$fL|C@POX{bu^btA8CrF*8D>I1EKo~W-j`6Dl?%cIqzY{6oHx<A5Tw$84M$j'
'r(uS_<08!?4*H$SAw-{;AID@yWsgIVWsSAS9cx~4q^VhrQcw>dc&uS2Jw29sAx}kGBTZ&@<_6;9?5L%+IPYWTP`*(;`;i7vJ<il|'
')eWstEFZ#5$g`F@BVMK@$LN9GxVTKyEe#H3*a8FTlr&||p&2RKRuWkzow;gx)?()1XQq>xxUHNu>WrkH)%PU$b;gW8WmaDfuD1E4'
'lbJ5hq?dvB>oh*V`S3^zRwMq{vl;<~v@>VUnKKqMg&lkI7^cqqm?@APF8$(Ym^I=_o|bv!uf@iB=FC~MbcirVo0-Scbpw%SNoU+L'
'LA4Wy<eoU{G+e1?&f#eku9k38Eez=J(dI(+n{>#CPQy|ye%K#)sP1$ggIU|gvq2C1w1L0I<C4|J^y$;7_d1U^V+Nr+2su~Zz8vyf'
'xr7Pg=s0mA^cAO1frm5vMo0W@I2;&f@GFIxFfVArggOH_Guhc8j|uz|(ygkky2ul=)<j2q&%}u+?v#n(z`oHDKSjc94aNioCDAYw'
'LrS(`ZPW+(#7J5R8yU^qNhlUAI|b@~nr0`x3}gP}V>L7JEre`CW^53#;Zu*c1`jnTorxFGnbqfrK@*=r7E782#qT#~s&hkU{upN_'
'e-<&P1jF}}P6yW>G-mwL+R$XfQA^#BAJLhCkj@D7gt85OqMSOs6L{v}rBgnhf{p-P0i$zwFw~-yzy{&U+BlM#DNcdoSgs94T*wD1'
'H=oU%85pRs>u_d{&Uuf1B}vRMu12vph;fE78AlsO>NsnAD>|5UdO06s%(LM4VFt8XwU0Gd)BGUyOL%acsq-LCs>`3!<$3FvsdO=;'
'LW+(vk4N^cwC`ksoHI6aJl)=)Xa`-)WL<}Q-{iYQo0)h#Wy*9)2*jCCP}F;x>IZ2#q+H&td33wZh7SE+W)7+ZoZrJt@iaN)+3)`&'
'Gk4}(9*?6nR%GdRr0ab3H%uZy>z*F401+`Ep?Zo-_Jk<1NRDX`ArV^e2Gja8=V*I_1h8i6A$dDmo;XK`ea_MPL}D;Gx-1~w%=AxI'
'qd*IW9yy_e%HYN2&6+ifr^ANfQmhS9)Q&#tV+9g%fuYBYfZ08L%5<$T8SzJGDN?3YuGUC^7tNV7hsV|Wdd?Wk9Or+J*;$);CNPo4'
'WG3PpnlJ)&)&W8bPYfMrs!E)MUuX`Oq`J5~Jff`Yx@oi0!myf%-^`iQrxRg4n$qP`;u~5jmV+B*=o$i-<E&F}bGRh01u&C?;JV#B'
'>^txwfTk_o_jYzhzmPVQX_$jG%+yPa{p66DH5Zu_a8i#m=3k-Aw3t7S<`Z%>VO5<c2;E4`@Ky)NC~-l}I1}Q-QO7ojpBiS8;pa%!'
'8=8;^>PBOqJhtzx)0fvBO3=7@I+!)#2{b}Xj!4WPE)|y?_@$Va^yo7lJ;Dz)vsSD_{YhLdEzYEVp))o5gGKx(QA?iIA`Y1u_+js7'
'=1^ivnuGG>`<N;3(#Z_h2g!Ov^I@~*%u<gnaX^Q3%#{O@Ypivt)ypItE$N`gpSeWLg^PQeqyUjlW)k#&lv(@pKZKe7*;HxPaYGUE'
'Kw3!Sf~jT3*kNC1t#8pqtd<UEjcgEsL;CunCT>NUvv~3UFETspa*WBUi>~iUnvSD=1v$i>$O{CgIENA<<3TSa7;}v@H!Z#x6^OYo'
'n35r!FGu<$$$??f|1dMApZ*uj!NDKEtkVq9M5Z|EPzp!O{h+Qm(qx0i4Ci$o55pocJ5!B_v8EofDDu#l%=?&~|6|OkW%8e6re1h5'
'21ln!MiBETOF3LTq^6lXXu^a;2h&%8sLOL?PeSc9kd3SVB(vs{xWA8?G<8!<;(wEwwsx+GymDwxo(4gErRhtQj-+W@r>>*Ky_|KX'
'dywvKn&9HGFKuQHZf*n9%vqgf!^PIicxt`LBQf(Zh0CEZtJl*w<TyIP%%L(9i*(qFU|60ME!G^9u-KOtGudWAU+4m}oYdwIVLjvD'
'q?shJw-S~YS)plU4K>y{w9h9mcsV<hQ&mviNt?c)#?)qZbf$)-2xdo`pG+*fYeM4Klbo>?fX*?Ydf6O~njC$k#T=+5&y*DmOfq0b'
'lDoEV#nFMKYx#^U9XgolIRI3t){3z~8%nckpp)5!<HhsybDs*68~%(L-U2*Q^pNCTamHW<Z=vS^d;l}qx6*tjmrw<+E&=X*u7@v='
';`Gy*DOp*%7XWq5Te>|TXI;$XjGRES4@+Wp$3Jccce=pIT_E7$m)Oyf!_lnLQ$`uLHv+korQk7{vHO6?^npPEEKsINRN-*7nc=g5'
'Sv#Ccx(D4o_^dQHp0~%C<~wba$6Aip8ce!!;i!jg%oD}u*kGs<>C7C$u;g&~9&V-zw-_(Drr-$<va%&F{BhiQJUlLd`bBuA<k-xp'
'LiFTOndzxbV=$9fCe)!vELz|))x(QF%l;Du+t(i^tcHSvG82+U*~2r)lQg9f$+o%{-mzif(K96ej9GmTLO+FqJW0J8hB15do!I8-'
'ZeC%4*$*6Q=1F8`j=QItnWtga%!C}R@Fvfbk~rc1US^JFasaQ5Cl*-gIVZ$8^V#|q5+|<(;aD=WPIr{ch3UJVq(Os8yY8g)1G4?4'
'BZUxN9M0Iums~Ds3Rn9nHso*)Jbx&U9v<G_0(Ucsioy1Y3G)krDaaa#K*~UQdSbuh&v}4>)*bUAoiGe=5vD6ODTS^R@w<eBU7%o^'
'Q%cxg@Z!RJZNI7F%r}`?ZZT1UAa`;u0X@7zwesNG0|Up5c@fLwa9LZIx}lvMk7PT--^K`=xqD#D(QH#jOPwA&DM}DZ&41wWw3szn'
'R32WwzVBg1Z<i_P!sW-#l$;aodykYe#K9H2&P6ns*zAEahq5vacD^#mj*W_n;80y%9n9+IJiPou>C7}CMHk^G!Yl&njICoelAf_e'
'`tu}?X8wV~?Ca+n<eFtLT=%Qgn4K6F1~sl4*~J5nDOB00KK1}77>L&=fWymI5Iui>JpMbHi|<ZL6?RlJYt~Spv}k$v#F=o^6DXM('
'&m)IuP~rOd_<FOA7$bGJp6X>K$A<)gyO2PJRS9@Gf+r>mp&>yb;qZWJd|rHX%;LqL<G<q-2%401XZ2F2h8ZFeDJt*D=EkDL>K72q'
'E>HuZ%zW3+QqzX&PWEJ)SS?AKALQvdCbPG12tZB%M`&nRXi`#4!lGr1QRc8PUteuzOg=vT_+zr-gv@vZm!4`wVh+~Dj8ANSK9P2F'
'&D&n@%=qQDUY0N^0RWE4?BxYVdC}s<iz7nAoa`;_otC;LE?o?;qod(SW1mciz|&O7QB3S6(3NULFvED=bR2pTDL)+;`rds1Ft)LH'
'q-&SrT#rE}I~j<yANC4&cUUk2g&7l7cc_mA5%Z%$7A}pCv!7@wm70pJ&1}TBY&KiCAS#Z}cXfr#@U1%TNKJN-dYpA;*rED4kYJ`}'
'^}vCI^R_^wxBktITX{eH{H<QLFghxVk6j6D*hm#G;1@4JfFN@I(xeCnQBI0}im_B8G8Sb?vLq8(?$JINGkmKD&GRH{3z&UCHL0}3'
'1GumYHRDWi%ptRvpKYPZ-lun7Nza^mVw-6b5EUhWlrAn9D`a+YA&|ZN=FW|cb&ZT;N%V)6$Z$P^yqj=geMWk!sr6JofW}|wPO^v`'
'sT$k)lTSYW*pagQ?5xcU{XysHlofOhGoR1QH0Zv6Z#eVJcU=VrDfUrOQE-Hbnhz)zlU;CR-!Osy0yaBkwuz}BLOwD~MTKl90l`eu'
'9n=X8+>#$Va;UzGBh9Ykkyi)Rd1Po^3b?6!1G0=)yt#94F!ki|Yqu>7CJGk#LFEf2ngEy#4Jj{Q&zZ3a3+$|oBx13o4xt_|{$^`r'
'%5rdXb_G)J0j?5f@+3#?yk|@{fbyHprKA>;YZ}nZ@W5b_^QDRLV9Z>0u4Un?J9qlBPM<pTD&4@;AvOjo3cN^0!|WRx89mR5ot<Ua'
'k07tEQiy+7AjnCJk4z`pyT^G1V3lGtW{x@#j4^|Gg@>;;akNr4Va=T8lz2pz5N3x?o$6zqnU;G0?yWA#*;D_#l4g);zjRhOut|Yt'
';ox;`@Gb;5D_~y4Hv2S%#M=E3`}c7s`0;(AVHV3R(bo^Vd0jZ##ZKswoQ64&M_o-P>?1T#t;NhyR~y;QHAo-%^~UXvZ;l^3bNW%5'
'L5@=ZWX21q@FF`X8=*kbMdGwKB;>l^@kedoW<(T&={f8G0Wr65be6(>2y-Bn*&UBfa9|DIRHu*qEzKA?{kQMjd69YM(5cfsX%=9h'
'BO_7Sfc~!wUYh3{Du{@6voz8ti^R9>>WB3?;K$3qS&1D&_(b_0UVld`D^mx9HIXTfIxa;x>ttq)@dO7EsME>TskY;KZr#4!X)Lcj'
'efnZwib1wtR20SxUxu65;XdIBbC=jilw{_7&BM+w;9t5ea~xuYYRdzTHJuqt14Yx2DY?qdy5*Tty@fHm+SwYXDDU06Hkhi&J$d}}'
'$=($f5_V)%_<S0(H$T?LD*Z2c@5s!#q{nY}KmNO^^s5|`q-Z~1q5^U%x-_B=NaIcoDcxHmKh89HUa0oeIFxF?sT@yBBR%n(JGbt?'
'tTV{1J9grqcdk3=nfgbChtrs6`q>%PnfygQpjH(KS`x20UUmbqHk6C(?V<goX6E24KRhmN;hh#%cBaYm=V}{Cle7e#6c2v9Ri>@+'
'(5+iNSFJ5lcke%T_R?UAg~T>i;OprLy+uz?@YQ^QK;R!|rD!qA+6n1Y1SYOEe(OXfX6OdI8O;l=m&PVVdwT~2goSu=p$m;O^RT35'
'TBuJegoeI8IDR2LV1b?vm;=3>vW;!T&u(1rX+Jtn&+x~CCoXnX*fLVWBLkov4a`1R)ywzs@$sK8Hb>er-y#%figc^~fIly!=-VeP'
'ixI|0Er<*W#M0?;X4JjGMw+nu)nz!;dgkEZg$s$iTy;JZ#_aDk-jwkX^5n*??m~ks<5b46<Nv(z*1=fn6e7S}5jC@i9Whytyc$8?'
'ceI#fC&#6XPl|{F%rl6v6I$+s{lu83Ou@}djygPohVwXB?NdCJnOLd?%mT|ylT4)R`nB%M*PD)|8y-4#s^w*d17p00fT;0CWy43{'
'BsAQOB8?({awrW<osz7k*)L1NndxOt5C*1cYN;}HJRX{&3#nO*SiU~E@B+8Lq^>Yf{d(*6&EEdu>vhKu9Y1lltIokd?B-7x`_SI^'
'j*as5|HMd#JW!6&Cv8xz<jGAOtm{l|lfpxS+?}a00<_qB=B()u2Tvq+rrD+NpBZ!KEg6H^*Ma?!$Xt2n#_ikZhmrc9j-NVq>fA5y'
'42-1?d<}AtufM;K6VrlKk4o*>%*fC`6i}ViOAYlO=YATelX)&UK8P8-Nf&dxohd_vD1W_k<L)KJlW}6vuHz?uxHK$EX4uXmfPpU+'
'>}zi)$*sSvgSHL)|1VwmgZfr5Wa;iqS+NS7iyl~p2%crnp~lqzj9Fl5ZXiNN@7%tZotAM#UYKrh>G0{FhqC|6JY`CthB?%aZIttt'
'PW7+dSy`Ex<BSddk1l4BK}yp9mYJ~mv3%1>lP3c=#3R5Yb44nmd~&-hJvl@2y)6A3{e!1|8ZJz>5W5L{eBgZ;5+(3)v&+iUfu%4o'
'Fwirw%zCWjZ|zbmxB1Wopp<u_%>wAfj2v<rB*8pu-sfX5yIN+hOhr^r@AQ~uy?wn~DNENodh*&^h0r)#=%Zm4Sc;Ih+FVitJ%(Oh'
'rg69SpPCeAZUIsMJ7$e<g~bb?5%1|41ewL)*1328LD#DRx#HHY>qk%CekV^h&JjjMq0GL3J;tJ4VN_4>{0|`;Qav!t;818YzbiDH'
'=rku%!>m=%Nz22b<uL;0B|4bB!CmcRAt?|69o18Rzvubo`po+8vL%=9DRa_3%XT9%hg)2=u$3xQ)Hx98Ol@n+Y#&2~FihFY|F_KQ'
'dvFpg<OhF4{VJxkAiD`cp2^d1?9JVsAzxo`=lT;wlqMEIyWbnPkHVac3`NpR9b~PPLH?cmCrf(=e;+>&EXt-MpN~>_uNB`wZ6w{y'
'K-b;Ue~XM>9g^>SwR6ISM#=47)e)nN<+eN$vmnk%Bqgpo6`C@Q*LC7%>E*h|$e_gXf6L6pv-mM)+!meUFOpu$Z&e|62HC$3-(lRn'
'SNmwRJEI^q$4)cO-a)YeY*QmO+4C`{lozSU?+;PgY0G<wNaiiTm^CXCJRM7Px|y+jq)9~W(qtEx$#@{ZIh383fBM`#71IBzsr^}@'
';>TRogG1|A=2`KDVd365b4YO9>`cvka$)Rw(2%fB6{-1%)GkWk=ZQ1(u<DOlx|y|_MR3)9A+SOTJir1&EI$5|Y@|P4y4dn!@6-Oa'
'8iVV<UfG>hb6g@8E)ZbBStuLf5pE*UMKzdwOyu8;fl@)odDPURUCIP^xi{vkptH&xt*l9E7CX6?kQW>b*Uxn@Pvytj8JT={qo@7y'
'&>O|8X@*Y}M%T{eWRH(doQ*L9YcwQ0%tO>JQrmNdV>1849NHY%i5Xu`aeFT_>RI8n6Fg1HJ<g1$v#I6TMdM?-P6=R(<U5B(hO*w~'
'4#@KA&F@^6XN{j19~p`=dxwUCxjQ1-vQ5-ZsD`?+1bQ&dP=zROAn(9XXIU7z@lj^j)d(}>=glKC<4YQFWtT@SxyP6n1_ruwHS&yw'
'4Z*?X@;!VevvQi6Mv%6VXWw_opX^pxxh_qN69mH0iidYd2n^^ih5;{m`vY_o+w;d@zF?Eut{jyhs(Pe8%g$kT48hEChpi$Y^DG`M'
'0~%dmgBf|`HWH9|A#Nk#C3fVlH82eB=fuj%?0kFk$;sBtrd;Oos2CWyhZh5UBJ>CSqWG~)LkYAw+I|D(&lt?RZKZFJx)%uY#p7I?'
'IN|4u!(j&_4=+sL@dC-YjgXL7PlAqAFeyh1ra=WST!PiZj=>!2?Ph0K*Ve7P()moza+?*lAQWTvfZYjT7*fFJhqBSYfC>zw<jEM~'
'Y*GK>F`Q$*Vwec+Q~c-7r!Z4e*swBdTrPqa#*>&G@p0DZXG)P1#_Z)KNC+{jLtY%nk+SUEfTNH1pmKrohWmqVA7iGS;xSTZt(*A^'
'lin-lP$#zQ>07YAatOmaMS**LsyoHcCS~bB0YS4%)frk?(K9-yVEWln-Sq`$Mq5sWEfc0nq$ek2<r<r^okHh9{}q#Wl-Y~V7sOg('
'%&J^OX{ehym;HD|f;n0GU)>f9V?%tsJ+KJ2i#x4S8m}%!Lx*UsAe9*k2kE7xCQYc_9|RZA;;k|bN1wlXgAAso@L_}zU2o%H%-~x+'
'gF@}I>N|G=<E~9QYTl)LMoC2w6LZWKO*IsWTw{Fr9_pAsomsu)z~NFe;qVmRcv#nlXF*VyJu&9sq)EBbfzgrSHb#bhRAh7zy50u$'
'rkXj@m6_G_1p{b1gWh^$oy<mcN>#R=T8pI4jTQKLP4x}+B-Kc`>u3){Xc1Cvt256to)qcF2M_jwb9P6)r;zaIMZ($Bq{z!|b3?tT'
'#Fzy^=z5zv+>0{%@$Fb*ARiLRAY!g7!g19|^?K-6HM2^8xiBiy*UL9Fh*Bh>!@A(;$cDq}j!BD0?r6(3j<dU`rzf1~Vwc3mu^7sp'
'{y&Ven91>RAt5kk?ha4O8TO?D%wZvRaSPb`;If-2NAq;ug_6G@Z|_}TV3wT<Q5o^wqQIGY`=S{`fp{qkS67Laj^-k~z%l9?;2?Se'
'=7lj%%#Tusv$KBtW15je(o!hV#6k|d1z-%!USw(ek@+7;ro*rjG4IzxeryC(Mmz2TJl40U+ijH?1>7qv`-h%K%pJQ~37*>-NINYa'
'i5c*O#00ZG%|YJw75?__u|&*H4h_*Tqf4KjL4mfr^$qiY1tjSnzJVA`(25%vwvk<ydZvPH7p;p~XO9ytW*#q)nkvYlFasbDwtn5~'
'BhYGB_4b*IeY}ITn8Tbz^>r`d5N0VZ141zkIj<g3sLd!~kWUuzW21n7_QA}gx@IiTTqDm|Qye_K!v$La^yZ87MpSvg$;y0&3@Ebw'
'(Y}G$dNF!<dWVGi+p?qzH1dgxtXU2v7E=%J&S!*}+(8O0g(*JhFvB|slV@Pp&Ek?;{cyB190@~@%L@#qy65T)GI!i2wX*_q!3!`s'
'XXezm=YICNH?=V&w4vw4S(#J()lbMl{w6r#h<_wP{&J*VY%f{nB=F(mwgx=r&6_iaoW4YEu0>9|!p*>7Paaou1<)lgEQthT7Fvn&'
'-buxXQkrl4d+Ov^UlOwino1KMWhWsU`-4CoOVx3&wp94jRBc(`2Y>xr)_8v(l-Y$C=ecv{kkV@0Da?+JlnyYSfEi6nrKZ}V(Ok?P'
'2z5$TAiesphH@>;dyH&_<OZBrK16spGfRcMc&WDGz&+R|!6QgYG%C}dLN)k)PKm+BS!454n6+2wNhLF=4Z_n@FLBgPuRCTAcn4VK'
'y?paVdU;5$m#SpDqU*3Q2Lc^uPjAQ^V4H=!OwE$xL8JQn@K&p9BZUW~DQ4Y7_(OF!1NqK2W`TeYjSUW5<G|8_0;%;0)DmtoGZYT4'
'HnX!@ZwTzN+eEnxqoF#6@dR7A(uRJzCmt(+bLB!OalOLAga~ImpQarO6HhdH+ay5^jz8+Gn(COb7&F#w)i2Z=Pq`wGG_9(ev<`$1'
'v{u_Yjth)|c?a=bEscN+$9TJ!!L$j83kU%Rl{x(Lg-pY4edFJWK)<$aC(TYXOGWA!(J)GO+0HOU2$=owj1^#n`|4)a*;)%9Xw>Sb'
')%J0KKMVC*guhKaQfJH<zRIv)zBDQr`YBZAh`F<u*|SW6dKe!54JFhLMdy5zW%ah(pwIj*kay!c%ZS(oQK9(q26m8{=^6g?WoA4U'
'iKjzz&~;;&tpFZ)IPm>^mpGW{BlQ-B!%s7pB*cWqLutl6VR(N7iS~_%6ePsh0_FiM+NiJP!9JEF!)A|j84nEWFROOzn>s9y4GtHC'
'g$4*hVP2cZROrRKqpQbQMmU<z%pviUN&_$hl~O^7r#JvR$b&y6Qs8SXeTURpNQYk;rv=1Bga-yv^6k+ykI>NQXiEuD(H1*ZNd05O'
'd-TN=1iD<0M;T8fA`>fiUY^Lx-YF&_JU%8W9F8@%+K=|1<&awcaY%6vYGOBLP-$L>ChOqL{^3q6xb!ZcEO|R*oE{69DeXR-(U6mu'
'w{KWdl1SQ(7=M(PXP}&rqRWI<Nf?OU!02%swk1ncCpTm|2$n2MOb8Dr<by-&TtSR8)?t*RG48lLnuEZZOk(zNVwoz2khi&$B+A$0'
'GTZ<&J@FIE>j@1_p7NKRwj*YFiqS{nPjxYOcR%X<3X1yEzlp4wR;-=bEV~6uK7g6D&c=17GUKg4uyLO1;^NBpOPp+Fs(<&z@Z%gS'
'De`<=4lvZiJ@5nX7VLsEFGxxXW3x<h>mQF!dzGhSp-`2Yj?|B0I(zunZ?mk-CS>Lsvn_=Ii9zoCfS@_h{P3XmmLVc_>gof077wH|'
'<IyiySH7z&+f;hz`oLgs7E^*eGl2pAa8fg8O_rK(=)%~=Nx}sR`EPIDwT~!tM9UT3gKrq>1%WhaW~M}JWUkn$Fl5{LL`KdD=X>L0'
't*eI*rM?ZTsnPUw0ymWh&g{Zt8XDhkcyaUT!wkzz<hi-rElQxVkJOoU=v^2a8Q^3kXDIf9$?nbNhuUU;>Sd(2{RKAUB7O65;8KWK'
'pK(o0MGE;uD`DUaKQ9WijwT)In#Vv=yv`9*1SkogKh-9C!qJ-6A9MPDOtFx>8chAtA<Bnj(@~gX{Mlww=?(ca;0_MI?NiZ^JEg+|'
'O~$I8`f0<6vd~=p{Oczyktu67i{+FQz<)2ZGnJXgCDjGF<0L+TPOL10^#_%*=105OOzHLB%tBiVGn79M{!}0LxvsGx<E?YY8SAy@'
'^`U0Hin0`;dfq+m#yeG4{pjTz&y+|%P1@VVmMpp0)^%>Is~6Vwm{v7RWyYgU99nz>y$OBTLW}h~I`XbGJgT=GFZrl9GnYwahS2WL'
'u1@}T<C$jq#wL$#Uo&3Qg`(&3wHv=l3;U5?WhX*gDI$&(mcDqRtssi;<BE2drq?)7nK65VOR|s%W=}V(9NXG+g%%Ah=ckQ#$WlC$'
'>RCn!$oC*>EVu>OTboX3v&b<Psiebgk0>yG|M&(PdyLNRw~e`%$6f?Tv9=P;Vmb-YR5tCBc52>!VDQ2*n1kGGY*UU68mAw>k&`2I'
'FlF@18J0A?0hd0V+*0IBLyL^u!utAujHEtomlw)!;A>T1`~w|Rr5sqN!)?9qNs?&#beSmEA=vxFm_H}U2I>sr7NRTD)Is*5F6;Qk'
'7Rl^5p{b<5kzpGf6^YqJKtFqW3;6!7<IPyP7S`hQ5pfoRO!(tvJ*4bME$Qxb%mL3c9C|UF-}(N`jyBe3vqeIFM7TN{NQru3a*X*Y'
'!3!6Xn9-s!oH@YIIOEZfqVUv}LOt80I8(;(bv@Ul05vlZ3r`njioz(<vS7Ex$Z#P8k>~%B$51CyVIB(dTkebQVdQyd)1RcH6wbA('
'v-OF<q9;>zFcT$JJaul5rbK~*B?`|pn$UYsxi|g0i{sK`m&ID?zkQuKJB}FVAaDLu7kjom*XrY(qdj%6UhkHrBmFAmWqmI77JFPT'
'2RdYT`-^vf!u)?ytgYqa)e#?33lpt0X<ndCW|yh9Sxwi5kb)E6i41HLm&G|rMwRBG<b*IH*Tl!w-lpDk;uphuT|?hI>6hhXA?;?*'
'k^EN59H?MC>m5M`7<-XFJual%q*_Ntpu0l+yUg&iyUmO>>Art*War8sSW@=f#IOaT%+XO3aZ=QLoH^9f&T6+QYZOsT8@zn)%$<r1'
'7~KK`EtL-b@h|9e|Lb2!UV48|E7IPkP<H$|GxEK)nZj<NzrT803S2t0swM(;GCO(jMNMtDkrg$^b49|am`Hz-g=$1EYx#l*A`i)p'
'z1sxZoVk|<zU=w>%HOi#-Io6jY40_@&;}<um9$&l1lOrVosT{Q8ELn&ms?G8^ZK`#u_uGPJv@E6<EL4OyN6e-{8C{BEU&1@6bbUi'
'ASXFC3TF<p{FIeG0LgB5%8oT|u7v@NJW)STYG1XPJgGNGuh&zJUI7A~S7-6~Ly(adeJR!+cK+xbPHmV&lMId5O=9MG^5;$zTD0w6'
'x$CN_gX`Rc1<^K{$goLna#R3%0|t59i?e1!OKA7bo+I+Iqh;$W;Lz5i#!-9ri~4V$Dm%NOh$zwrA3oNdmqb5)KWa9O>CgB2P-gWS'
'kULr?5EP!Uz&^|2oXWt+E<PbCHWnCm!{%~_IWWHA?eFPonQDfHS)}(L6s{<*StWz|cf|NtJZ0^%st=zm5QC%0haP=aIaZ+w&`YK>'
'lY3LE*Hfs>9zo$T-bo_yz&m48hq&0J7@=k6(5p=O_z0N%6e#%2EkT4iP&q$c%|2efStc8Vzx5Kvg!B@YCD<l?_p<AQnO|6m#BO09'
'%&eZh-HBLCz@n_ofk(Dk7XFK4V*D+0@4d>*XC_8OfKT-CWo1}h!<hG6%s9BAOjd%;c}6DqV*QF?G^EtuZvF!K@MD@a%WXjf!OYdw'
'fDE-a)N4RkBoAlyj*oPe<h9(nlqz*vkQklB%-!9WYs_3aAAaKeaIwe+9Z}VU#$)OGD$5Gi;B_6iovDNd(Z4z*uU-xg{u|6gCZ_hW'
'BxZL!D#5`Q0rAlXb2oPec|#PKpbrk;&)J53&1ZiS%N^#&Mkm_l7(SQlS%gNzD;L2uH^tJWo=R&Dq;D=NkyYU##<p?lrHS_X-OuZ@'
'-j0E%(wSUpWMr2}V%C+2f-&=EkQyOE-wHB&FSW?+I^R;4Drd(;MK86R#u(hmU`9qk=Gp8zQ#{eusI(@%yrg7xV;e3MN8UA|((n=y'
'r;j2{H^<a-zdw2SyVjGYP0ZME5;IRHb3EBkQO6e1fN0%MHw;Za-EAv~j!bkYWDK@2Y!lJ7Hl8TU3`aC6D_gO?q@-vUUPz<LZ(=-u'
'Jnl-jscg6%sc%Bwqvl52+q!9MFRV6^1Hnvfa7}72f-UHinc;RpfLY+j+})8oJ~o-{A2}~9(Mg^;_>>X605bbV2}K3icceNL6&0*3'
'Dk@r)tFej(^Kyq&-Ei)!&p`gY!}?PNGb}tJ9A>gRYYKp9Em4BWwkRpk;w7;7qbHlcKoBMH@eK-h%FTQ}G%h7}DI5iRORIEjR1F<g'
'mdPNrEQf5&jbO^66I*2YH;x>Zbqbge!ovK#JgCj3G>!nae4>kazK6-+y)0quf=GcNBq-e9R5CaS47+6!5fRb06U?w2q*n~%^=0b|'
'WU?YzKItmgf7gv_mG*ykn1|bDPt2X`6&4ywVdm&&rZ$v?GA(cr<<wio&Vt#u;foTpB*VSt4sr2|7cXAQ{M4ui(@pyNC6$1=sHk-1'
'O_HE8PzBd*{#5tWF_tfjydAwW&D6{;avqhL(iRKrz{TUznO%TvIL#7TnoSpadxp%1%woxKSE_>$FefB1Mf&)tjuV%amq6Jlsrgd#'
')&GMjLe*Pc^T|uXz}BHr@-i7s%tCwn<N!ZUFJdK#vU2E*Gh>M!nnuJ}o+~s}TwP(KguwZLS(K@KG$CIY9~~1FWxJDD(wUG`zP_kT'
'wz8<Cnv{z48^&yYUz_U9G_{k}uXRRE@|TA7**Sk<SqZ{I)g2HBSaoxT;9#QR5t-QqXU3X41cpZ}S}c+v!v<y!F)@JI-b#$yLVD6e'
'vZ5_z1tqK37Pe{T3oKQ8P%D%8b-sBUGIj>x%i%haxw&y(W)9nLrZ>UNp)pfzQB4q4O^h)Efmk$Gf*_d_?BXDEtVI^#JEhhXlx)}`'
'la;JJnM2DpSM1gz7E#I}>3^@!e{gwijwB<~I5T~DT$rZQ1f7{wQ=@M9%t19Ywm##@3k-^1n3!Y(m>Jd<pIA?do0ljin89QxE2%iV'
'p<rcYO%~;DdaBH!WOBS~Ql!$NGT)OY6oph#CsTI5dLylq>*<^Ng@=&4WAI4TR}^MyrxPyGvmiV?Iw2|4MA|LQl^fUR0ezRWF#EL%'
'lgp-bSy9ERa|J8Q)@O91OD6>M!_=YIT@Rn5W`*+cm8M*6{UOoZe2nZB-}FCjZ|XE^d!b@vW+lZ2lbA^xOrfDKN|H1+VgtuHBqToJ'
'^X1W&sf@hAOldnJHF8M)oSFA?)^FIi8Ouu7l{c3ctSeie+w=YRBoQ9@v+w}&1tBETFaNr;t?qK$?@bqa%~b^=g{g4fqL2`R8C_mh'
'=LYiV{-C-O2^TMp4-H?mc%c(J&!`i4((m-^A5XANUTRXOt}RX%SC*B@&dbWmH)m0EW4`>;DP%XQ_I{Vw)m*G^La$rB*r*=KW=%5_'
'!d3@CSf>FFt$!FVP*;CuXiB5S@gCmsLGzrftflDMDs=B2=dhOu#VIyw?K-ZuWbLZP9kQ~@jF$+hgsJV}pU->H*Xfj;xmTY@QYXkI'
'>nxG~(goo_q%loLj5FRGg*Qjn&N`0jH45M8&}i#CeP}f*N5M_?E>kM9vsJKGXx3O|Wot@h*UO43H{!|LXjSY>h3Zd{|0w(xY0H1!'
'yPFyqdy~Sl7REwLJw#JAs7}tDF>~hJ_cMFNdO4X&;Ryfs8jj%5yLaZ6S?Qnss<9FD%2t=I*?C;H@j#Y383Np#44qEZZ)BTU-X?Ck'
'`}Ace-IB6qi)@z%YsQ(zJZmmpKa*?@6x!bvEzVW7Uub*SmfH?5=FW+;NqS7OvZ!>8>~c|MO~wn&IJfB<W>x!d<X`no>US&eX-7=W'
'*}2w9VNjlRGtX0J6_EB^@^I%6+1vaD4yG{Ea}fQutGV4T_dd)@IZOJ6%X%wIR~N}{7S*md)fhk0+kYw=ib7*)SDTJCt|68veQ69f'
'&J+(ECJq8|UP#?D5wD@ww0rQ0ax#;ss|@}?j4rn|u`#b2KP)8cOMwBs=kEUUY>f#m8B?5zKMY8jrWxJ4b-l#O$P6+=d8V~sM(vHy'
'F?)mBzFvbol^<Y9DJX8w)62{6Zr6zA$jw57jYTq<>}JQY73yS}JiW2pzzaC@TS@+S(eC^nT`yv>Ox<D<5-7}Q$Q-tWN8|j|oIsK+'
'qs%_0n%bDrVO9N;H+rH@z1%ip;vH0G$bsWsB-_y0aqztQm1B4)57pzEuVDMz=2|Fpg?VSQr;T5}coCHukLq#*<0115+GbVmc%{1w'
'I?kq8rm*sH=e@qc+=1ctoTewwM=yMF7t_P9hI4M2t&|m%Zd&#BUInq#z!)B*x>ViaBGuIGbAPMsIujj2lwr4%8LQ2V8XY_|H=a9F'
'7c<<Y6fz5}6ff&FQ<q_9-HrY>MQ_(HS1zO9Hqzdf|7Au=fvi;4_-+@z(4$nod`~P9z0K;_OA}*aV)c!5)BrTGrJuy<U`DrE4c0Id'
'&N<Os!^H*etUA@zCq=4|kZ$(2*&@KIYHPZBe*g`*e2-+TG+McSMM=rZn@@LPRwY_EtsMCu9p#(9*THlu5t|(eZ1ITbN!h9CI{a^u'
'nH$QC?F#4_i2Vz>J>xaZ9CfasI`0IIw5wCPR9)4mQoVVclh%bTT=qYIHad!0Iz}sMR~(fU0EeY>FM1li!(-Y<&tY2wrCBO)j{)<7'
'*rn_`BklBKQ<mHTW7di!LD>NCGpL(xI!>B|x`c3~r}CY|c@nf3=5hPeVWjSlPtAW(8<WE-FqpZ@-&0m*$PUR0%F0*wLK|6XN-_Sm'
'lwD4SnZh<IAq*U$QTD0XEG_0AP3kNo!o8tS$i;I`IK-xZXk3)OH45Ih2Ww)&pCr!BLJNw~>s*&>_?%oDp}aM+yHJ_6Vv9_6TDG!8'
'w(CKAo_y%Z`=*kADgMjKoEbBBL1<`bSaet@TVbT-pO4t&ScissdFX2JgEDhCI<|wsWP0k<=<(v5oQL}AF{>MRL%z|6pCB(%p0uZw'
'Y+mv88JVoC?7XV`#t;pX8V_KIC)Q2mCeJ~8Y=wdUm`15u0Y{Owl~Y1!2&Ltzrsv)mTi6gf+KFkNk>8YxFSy@${u}K&zq;^1ydDv+'
'SXokV{_B#m;&sg`x|;hR%95JlS5|cs<C5lwM2BKWtdLb_M88=lm`$(^3m=P_=zB@Cq22K{Z7X4>sNf2;@E?Ew<KuT1a;c*>a%nKt'
'bmg<l8DNNIEma#fl*t<3SNvahc`#jM=8(L2ZYXq8Vfm9FOlU37pg|8=<ygl!`NJ$vJaJ0x%?8FVB>Ibv!OY5ho3i2`V07O>*ZxMk'
'ITiWhrDr*9Sr?J4g0iye(i^9%%2pP%jEVd|?JDF~Gjq$BC5scnVG1W?j*ea?WTj=(O2Jdi65L`JV?Lp##UWbPgsyk%>bZx-WZdo9'
'xriwJD<A|9p=I!8o`mwrx7I(+Ffz}2@>^R*QCazximRtqm6XUj-zU!nvvY*=<}O~eXg<p9>+R<p=PNKXlB&pcp8c=Pb~2Nq!$UO8'
'#ICuNyaFv|Z?AclQiHeYY5$G#f!VFFZ5;XgU#&lSF(u1F@#$+M=jgi1ifwz3+$aS?GB7sth;`Oyvt}<`ym&Fj?Cr&$kr25=$TG?j'
'D>cD{{_l;lM8Y{F8=C7(*mv5@c%>Mum-gce>`V<_W~ZTzR_?wTeIrKnNhN}#7cSjOvtlJ1r7Drf+12IiR;|DK_1%WbGTGQMT#=2!'
'a#><TaBwhDo8s#i7B+vG8*A{w9Zja`=r?&RbBB4*ktIcRu}(weTnGwt5M=h@+r=5Y%}YVk$ZtG*H#`o>Wn`%pQ_q9pm140lZW*+j'
'6$On|C9=wvJ<q=@S-EpeW;uJOWnyAjFtKqPCe!gtmooF)cRwWczEH3f%*F3v*3lXhV-`4=>Zu04hhBI8g+67kIkJ0nz2ReGCReGZ'
'iO0_sicO(AHDSYbV3AgxI`e#Ajcm;Ou#mmeDRxOBg*hTRd|r}Mjy#{dlxVb5#Dc3g^YL0j9w8aQpMU;-W;grPHbnK?_qT3eK<=r!'
'%^!<lX_{Iw<uKTbmI#eZ!NfQEQdV(IwrSn=jk_NHbVxSV+E0c}VG>XqH0I!NKc}2rN|8vN($rk|9%ik!m{<`eEDp3XVh}#b4WtjN'
'j~FC;t@>P%+p=Z;HnVTRHQ2kdOIM3Zi%*tRJ-YU*Ot+QPlfsfGCnY98U57)=4_~x+Zc?nhR6_1g^hAyrn%YK1hK8sk8$2xUe-7Gz'
'<9*DQ=9z`>P=8u=9eILl4aH;J>C2j$n3UusxBf;6BeRWFcW%l`OD~?N=<m2*r8{(#!m4vhOrkR{ibx!v%_7g>7Zix0wf)%4&N`Zu'
'!@3Dqa5(Afi|+Sz4-O6gz8ATl2?SU5W@OX|t?ifQ+AUj}l*E)<ecO%(-%eHC?I<r_ck0!d-rm+9b>(QZrCG_@QE0%0&>Qn%>k;2D'
'Rvvlv<@fenM1PuHlmNGrh)rE)&6%?hm5ui?3t9T@24DR;GN|m61Lh7Oxc4uO!dUY&MIF;;`O>5qi?5cf?@@gZEvAO%uHIc|s~R5m'
'3=ExX(=m5nT50x`g_DrZEQl3mNy)+K2Z$6gH*y$*naHoBwN)qb>>Svvr$~KWuKdRpUk>$2(&6_Wy$_U|s)_N*@+9FxzNtxJ#!=-T'
'DB-}3yLX4r-8m;a_j&+n)e*Y5e{tGJhGuLb+A7u8%M)jg2xltlZjnr{*N734n;sRtX#O0{rZ(6{MSsrhHhvlr=c;?~EDs9BlcU$b'
'WmIL!9hNMQ6N(D|kyG$QiMJ!@?|S)%vZK3WPu0UwRVRIYUfCu$7K<z_<W><>=8#x3qmgIiZ2DIUL^0cM4CaLkgL(8iAg-nk$R{P0'
'u*mDheF|tu_uu*zjB}g5O>EMVWwsd(>5A{);L*_b(blS_fve|x-}K!BUJW^7Fx+uQ9$Zj!LYANAU}(22LCqYL5D^~fFUp}VzGYo_'
'b$PY`Fwde@Pt2G*4=@MvINDn_0cID-9B!7k8~5;=jGpa=v#avW2pH~Mxm{B7(q)!~$t#RA%v6}_+bP?B<3>fr@jabN;B`S?ci_S0'
'=H`n(G{|JKb(Px=@2YLQW#M4PT$T_4n7utcF=m0#inb15I5LvQicM5At2e3#%nO4lJH%4*c%hw?<d$QEuP}A%Kfi(1hXMsXDz{#~'
'Y*|bKQ=Xi>e1$Bg@FkL`cet#gtF@~5SpQq#$__j@(zvFeU{k}cs>+&jaBMkv>f)7_8!c%Tsdh0@QITl<zaK1e51%8<k<jK#<gC<e'
'?&8JaJZDWeIAU!As~4m)b2QA+(QHLsJ*tmY(&w+RkXG&sBrn(Y^JPmD11!wa3TkS~&sG&(mdN*SXgRX6s`f}r3-a`9*`@<6cVDO;'
'oIihNSMl1)%8g$i_~*4pgCkecU@{h!IoyHPlvGuRm?|umE?N}A!|YHVwiODoo<iQRg`6#o_F(tp*s~OuF@Ml_;JF^ws$@7{3_~i3'
'%bB@T(vEE_ZD_ncD5=@Jt)jK^>-~*K8j-%%u2JOOgXRq~*_uro%gU?1-oEef;p3;z{(O6<cu5_bpG0Afw4*V%Jx5IIEaLF>2~zaS'
'S+lnehDvNjif#(P<v`|Her`^zI_XXo%G?8)Z{>WGmLhUXPK=F7$}m};mT~;&o6jD-F{nH%Ybo8fxw*9p&fCK`zAi2;E-zbGzHw7!'
'MQQ2k)oY43R99Djz3Jj|=47WBjM>B2H#9sVBF4#xDjPSzU07(D93JZJ3F8AZD9nM>jd#?7;ep3<p}XS7HlOw_w1@_~7>MfV>=f(I'
'QXQ5>N5{@~W2HD0Ts(Va=a2GU@%ep?Ra>@J_3!FHdLG@nbnDj7KmT%O|KY~wb1heH-M)SO{Fy3QMP>fcE9njsEaM_!4v!~l^)6bx'
')XhvxRvW5r1WBzMpA;T~mfFL)gs4|?R_~{&DF@+jwV1h1W_h_chLFtRo0-b>*4EQ<tb`FuBO)T^#j;aY>|*5Po@;Ebm)CDNvSxkN'
')vIR^)s@o?RkhW!HJclo&sWK0t5y}Qs@!(s((St~4K?Xj=?>X!|M{UL=4dyuK6#}XdiSYj_Hpw=JU!LSuwH2r%B<cagIeC?uBnRf'
'3XcV<s7{4sDm%>cL?X7W|MJDaQ1_jk$TVY#CdhBLwmx`Qzc;_JaZ^KMYx7Gq{x$r30H|!$@L=cT?#Baz-8WlX&bPE&K62-N#`5tB'
'i`Xa_$LHb9;Y&sO-_pXTsadW<d|eY`=BhW>fscufzvvB$m#pD+K4|9<-aNNYMY&Cx$fI#>Vs`S<q!2H_?7e^|%3|iPJoa7J%YoYu'
'B;^l_&m6hia98ybdEKQ{bvEuh+|tpyx3O_oRfP=d=Z%|7%QhN{4eD&_91@elBXH)>goJsYTYi>Jjf=c8OA)|KPtO@MX7I3`Q`Lba'
'jV;RMY0|^gn}VUfEU*Wh*xB+-<Vj|s-GZdWSfBFwVN*pZ>G>!2+~{qTU3`~yc6k4thr9kc1Qp|p^Vj>{jov)<Wkq9SW0h=WY316r'
'>oznre0Tap!}?Ff3QMP?z^Kq5qAh;ZBFprYHx%Z}d6xduVb&yU9*DKbQST$B$)VE4%t4t$!oy<|g_e+6?hum{zX)ZH^bat#PPuje'
'(cYr9SClUle;>Zp-+JxYsPY{QK;I~By#1(O_2Su$udDw1@WIj|ph4DER<12Cmt9I>i|ho^fEjN&@8=(DmrE;2HIg&k+`YX4GZ^DJ'
'b7qm5N%gQC5;G-c5ELHn8yLXMeDe%2CnkpDM;yCweEN!G2ezN;>H+3Z?z>LauTKV%H!v-5wCCR8uNzJ^G!LjoU)|Uvt2%sUTk*P$'
'l^Zv1-esCDG!;#bjS34V+P4S928gm~3vQ+kZmzJi0JJ~n%$-9WXFSUlucGEr_FLy*weq2%v2z2M(nqf(M&pwfC*Vhbk;!t|rs@M{'
'PCrrsO{IMINHy|WIr0KC@p_y0*KXOit)%Ko&!eGdSN6y@96a7oxo%y_$(k9)<Ma8kK-+oa?c3)?39RH)*^qt~>(2+@&6_b})~vue'
'npPJ)PYtt;uFdWoF`4!Yjf@g7^Rl1j8Zv=6V@HC07CSw^plZj(VYGeZ2)Nx<$Z+qAyKtcy=#0yi)mye~Syx)zu&epnueX0FmHoBw'
'?*)Hbxjw^Te2za%8urDi#Jy$-qAmV@iJIqQ8NlarTs$<bCUHJ=pLDFI$%dS-OWkG}Zg?RO2$)jCrwWE;QZyW6z#ML!pPZh)y&3k_'
'9tDHcKhpmi8NN607&5<k383G#mTuf!352+)d|mN@pAPTXQobVRuNlG>DYj<7k&OV%ut>wh!<8S+{5xe~Mc>R}fh)?42Le3l%+weo'
'eM4>!)SngDrZW2K0dpjDEC6#rdb&ee_8+P~Wyh;$;J)kVzxxWga}DXe3r#<mBK1c3vU&BoO+aT<t}82&ZEI|(u0ATxIa!cqr!Pzd'
'eylHE9p}Z5wiO#uL__2n=juvg4#an3=X#<!u3*@;`p$DSyQ%QJebI5YGiN+M!eA$b!YvvWEnMa%N>6F+9=QAV?vtJlMA_YOv*q=>'
'L)VZ_SiAK0?wz+Ukk>=17tONOK#D7i*OnHSmep=Qw8?_8bFWFAy=!zr1i|dfPZ)1bwvyTuOaY$*yXw1R4QJKzJY&vW)PCk^?K?=`'
'CKQcMMMgzAm@@jF=-DKNMuab39J4gmHpL|WRFnAW%^P?20zq!<xOq-_b@Lsh;|jXi(|mrQTlM<cYt_4^qSa+<i%WrqUR$}P>e%`f'
'#>O(!+581D(cWIf%BjFXK@Q32i^t>J5V+9t`lrvCy97T4+I|D%afT6BFwOx^rh3m`>lwuW*;t$q>z~ZBN!cZrKe~DL*R2C1qsXR~'
'n?E6^Ha{Be_!;X<u)n42D)Q?3lc&R~yA`sc;^MXIz<5_zpQ*7*pPQ8}jE#x*B{AobnI+<I4KryIJHR}1?mSI>H>t%xwIBqIxcUg3'
'Obvzx3{nEZ!r?e42^DrLvh?rVTzhfrRb?OY;7rxsE6OeV-t~9<gk^f&s<?i+b+k+N)5Ye2;qK<OGC0s{H+<c2cKu(NOqf?4reXH6'
'lamzm!#p-$%}ni{G-c-8x$0pabGs5C&)#6J3iCJ393EtdVxk~(bfQzP$l_e<m6F3dPN<#?C}mw0EqAZhoI!5hJB1~Z4<288r=eNd'
'Q&DqBwyUF8dG$+KS>@V|)dvn&pE4AUV<kt&dwXLU;=X=<cI1^){W{w?Utd>O7Z(yUMmS~0thr=wP}iREnz_)=CiBf}hBy&rjukL7'
'S+zfl^J|V(5A<DEz01Dd-2AMu<}Pye)?w5OA4cxgY`e96*SlwHi>fPSds|<qdiTmoH*F|dzvW`SWsYG|Tr3z2SG--y_%BF(4#Y;n'
's3322vCoBCWa@||jPkhTmQ^|$65-5z<IK_Ldf9OiKszT0*mBq8E%o^gN4MO3aIx=or|G#ndj{84_bRXavL9_`_u`7`{N|b;s;l~Y'
'))#NAEL(l9cev}p`3<u5B^d=5?X3(QgwuiRjWUOXgxF5g=#5vB&x8V4Ek@K5Vh0`__Y7W0jxlm{7D#HCRlO6kg-|yqx`{G`D<_C+'
'_HAwM{O9?R*M%p~{M>T4wpKNG?Gj*C0_}XZL)lnUQ(IN^pl?;#hRStos;<1~+1uKcpRv*)Bi|v%HEv#XD8?Kbp1@4i7)j}J%Vd-p'
'&NrHUsBk|eFdlf`98wK}E@qft0A(Wu7<S`w+?K+5TWGZ`?NVyN>3!e5+`hfLPnCV*r&Etk9sCjLxO8z3_}VT6d0o}{;_LEFRqKi_'
'_g0jxtK3jtbo^1*nJq0(bJF5gI5_3{1&4+Q!TpZ>LLwGhNHwb-`l${9vw*Yc4);_;U2Q_!p*_kLl9)N~XAb=gHAbBh0rThnhE6La'
'*+&mH4)3aI92)A*uI*}gQB~WeYCU@zt`GvZ8@W-^+h0<?X;b;yU5{3kt}8DuFZ=px*WvP#j{E6z`N{cKaj|G$2)|I@umx<AIHzU_'
'1%Z&62rUzPX=#`VTa>GAtf6K`ry8^=K}bjt8#329M8k28HB8M)-%+)%_v-qM4||Z@V~6kk+*-S7c=Y_q<B)mqE-;)LWCM3gDmPZH'
'Eve|NT2;QTysW(VddJcA1t$gy#VPhozCXbn8Ed4Ox<^w*{sIAHChwj|%p!o9$J1m{aVd%Os8y$74hpiAyaD4pJ`x&rF<yHu*UR?b'
'>8;+^_-Gi(I{owEzCDNbkG?tc-Qh;K*0SqGKhiIgy=Ykj?2XDIS!*LOl-5?37M<zYa?C2fqiL^&+%_0z=0^%en&4McF55rW7h~4i'
'0+@rX(W`4crc9YWozkF#!zE<H1IV34?#*Y?JZ5rIQf!P}PB1X{ulF?6Zt3b6=`?J(-OyitsAYI~-+^O*c~o_->x@!$W@W|8#>&#Q'
'#l>r6jm@&PrE7t$w5xB|*^HF4NV<uYTeLvHkBp35>|~o$KTe^*d~d@#=7Ly1a5kPC@+K?zxCX|P`ai2%a&t+`TO6Dj-rW{?;=a5*'
'%jD?j#j__C3RkSW)YH86@SeWWjy$W{>n$x?w)MX5-*o5@V16_DY}dmh$g54|6)&m)^O`klWEJOSYf9Gv=)c}*IGADg<u#FLX^g<f'
'Cn_q+pKT+N)}^1^eHpgt(yy}<pw+^jR0BxO3}l1o|2*a6PpHhe+k$1C`}$cLDxTHlSuS6;bfK-tA-&-2)$hw1syp7jx|wzISj%9;'
'!78M$t8)9HGhpH#eD(E<Jp&{6R&B28UsY5BnAfb9otKrCuG>(xKL1Gd=5)K=byl%4Q365Kf*32-xEy5U<<RJ@6AVeck*OQbObDxb'
'`(9@}SB<CcS^e?H+RXUAez3C+GdJ(qM^f9UB!8jEB6-E7YvzSpx9w8Cx$!`J@|W|EHXl5NT)DY!`$52r+<g8^^P`HlBmdk~{$;OB'
'hB5>B*jT!*vSQQbY{mX#cJ_64aWP<!qhbOgC){iL@%WymBX>s!hxH{UwlrpvT?d(g-XQha#<n2fXbvJi3dT8Ne6Dn`BhzL<QsQ{U'
'vXp|`mokoTuj&}=x|Yj6cK+`99S2*L-(B6j@6b7zrTO}L#k<2tUJO-iT=&=BDgeE@sA#q9>ur^l8!AgHRv4X2x0E}8agGWA%;H=u'
'zf{$B|MFm8hD78Lh1N~rO*ox-#C9+!KdPT~<hau94Zs`?%$OH%^k&B{O|+aQOgVimW99a3ySkrTyPI`<>)pPM4O<6?t6FPOX4UZB'
'EBlWO6n6}Dl~t~k^;gLNauJY`%B>rK+fuP*MQQ<4ZodRD3u0mdMD^+}XTR^htkjd*CMFQ_tnSM~)OrNQ$7|W5I+=l87wsfxyco&+'
'OHx9zrN|-UCz;iX+FcKB{d~5~?7Lk(S8KL4AYEHqcI-QL2HHq1H%}J7Y%cEYKfS85Y}F%~3^Et3E-k59S6aETI@{DbCuMok(wLZp'
'#mko2W$9}|jH!8PnX_X9)b}8sfUDl$Di}8T{Saoq(1>VPQ@!EQ2_m<|Bs)2?_ELJm!P=|mfBvc2AfutB|LYw!=aFAdoZF5vk05uS'
'9N2PXxN6s<C)H(@C9=CX^QyHn*~X0<Hg8?&X2Y_I1I&v7vuz={%fG(9!d4KCGjp7694Y%9!;nnyyji;P<4LO&zGx4z&`>v4=J2Sw'
'c=^(0NjdYLWT#x()pF|Wsna*bXREs&l+|wSK=zz#Jh=TdV1A8^o;_1jJaAoh<m&z6b;U)+9mPPRp@5Xh@~f(<tE<zKXXiL9UzW6R'
'c~X)ogH$tg9mz6v@bN*r@^WdrG-I;y;ml$FPMM=4jO^vhmnLP4MfL>;f8KfW<ms)c`rlOzHtsvP>FwKXtzRFkh0Mb*kn<O}R_|4A'
'F1mdEVo7OfsqAWT(HeBDH_CDjZQ5LYP#9+<0@Cq$BGX)4K*~p|YnQX!_`dIDo->EeOui-6dc!Y_FV<HLr{*LrOA;1}($dcEksm#L'
';!v~XVome&P5Tcts=9WxZrERQ>IZZowfDrXZIvBQ)~vqz^Zv5p;!;^lm8=B44>$ZZYhT&Av+2pUg~`j8@!7eOHgXD;Tx^>p2n~bG'
'q`;6yI$)*ddzs<>@`Qe#Z;^=%rJ5!!Tg0}Bby#_LcYec}QwMLR9^2gAvhU!57G=w!*3CF`D}rn}-cVif?o?@U>$#1k#bBgc8lh0H'
'F0R}x%iL2_up)VUop5>7Y%I4^lL3_b$;?P!zW;le$(uaTn*3nRiZS^J3174r8qmP;7A{-P`a+m?^r~d#(Gw>cb4_Zh-|pJcu(kJH'
'V?*oq?KNjk0A1Gtun$#LZ#>ddwYK8O!OGI&wWYGg!?L0^Yr*_oCDZ#!wqpE}LMJzoIfK@hD3`fxKGvDu18*AYLhdxg<;8zE^P&V`'
'Ko9Ae17`a#ZPSkBrk5W&e7r+^Z2gt<`wkx3^v9d3hU>LEY9aGT>j3g@Gq}}comYy>s+zaLWuRhN!$}#C?RD!aH!n^7XU6h0@pzGx'
'zLd{Maf-!v02rH@x|uq)37I-?2Chmcu`^Xe4Egw^r9z|Gvfb$gI}ROgXws|Q+)=iD`@!b79orgOw%6940Y2==6CfOWw^db@e%W_m'
'&6-`!m8hMxy5c7ohc4f^d4Ib2qHXqH*trb)GQOT!0%V4}So^A*4wG!8e~URHi79zLn3u;)N)o1L+!LiAK6+^1`OLF5=fA9}*|D`_'
'uw}=d^N{%fu<M>SBgnwIs;bK3y}z!lDB0Oqv=-VNrIn}G0p^O0`?k1di^M58+B<*fk6#`W@qT7{uTCN`N-7tF;xi{aJTl56@A9j9'
'V2mbyF3Odsq}9~!ICwYpMD^aXhT4PG%HhNN&ou9=-FgZg=M#UZRA)A9sH~J-KeJ}-sxKQ?Ly;~mEjzk)Q+avyrrH8#jv3qRo))t>'
'*(uB$*!x7MVv4AuwnwlIW@pNzh^KpaqRjP!ty0V6We!dfU_Ni#UVFx1{l4?^9kmSy&kPQ4JJ8$+#u;Ni)u9~eF9yt&tL|)*mC361'
'%1VL8D_OU8OHtWoFsE!@Zr5a{BdIM_6cCB}g1T-mjG2g;Yg&0a+t}D>O)xWpg7}e4eZ}Bwz40-LmJ>44WHsBi9_|#K+_<xL-}ZeC'
'H~Sve9&T;i3dR}A#uG5JycyZGVMB3oW!1&CYf9Ht90Ard9O%mG(t>T9s<)>nkKe6hw+G2=xL=?*N2_p69e-Z<q0E6ne$lq6dHtgX'
'-myvS-L_UMc5JC_uG2qpzVKkp_H7Ms`&te*v>w=Av*m~VFahXn)#$6i-jeFd;>yxJ$5$7xEt4Ht1t-L{m1X6djlQd?t`UwmGuKW;'
'm#_lD|AZM`rKi`3X<S-TgHQJ`dxd0hL^3<Zf#sT>k$$-3;9c>_MtSy@t=kWsQ}s3O*w=b&>-L%-wgKjQXZCdtbqzLFQ~-%sb+Tdg'
'n$@dir@mZ`Mn^YR9~J+1)rpkFI`%*6)whU?hkbC=!b<B6j?Ud!w|h!1gfrUYPP17W7u`)Q(q5i9_$E`7{Fi*Uf{bG|MTf778}}A$'
'*}Api*v-M`8@4yJ9;@BD<xDj+bbdP4th)02aZ%N}H4wU@2>L0znq_4`J#X4ndnonq&FN?;^er`guwI`TlR#$X;5oz?7_|B0sg=h%'
'EF_JWwZJJib9g9IWc#UG8c@zFj<!nD&g2}d-df#o>W{vATN<iv9;>abL77{BI<)0&&(+S$>nh9EtXWljcr{EcD3vu=l&sshY3r6v'
'<pxdpXc8ccyfF9%(KoUSi6S!-3xK%y%|-Xd<9!ITySryllv9rF+t-;{#)ZjgX-8KUoaxm&EC2iEty>ySv>-ia8yYGeZQr(i%b6|E'
'AN=Xij;lj^o;?0??OGrmmBkH3s{nP0Y*(YK47_E1nT%QZ6)cW4zD`~-M)XbHW-U-NlQvN&nCHxkr`r59YAz{1$uBg_DO;j^o|!F5'
'PflBLFa7A1JcD!74sF@GrTT|X)xC!O`@Zg|ZP-zLy&NtcpE-PJ&)X~Kdma>3ptH%^t*ckbR+pBRlr~qDZ``tF)A2M5sOkPNAeFZL'
'>jGkKCX7Vo8Qm~b)2*6#G;7|xB~;%E&pIJ{umrQOUyu)Qf%-CYMCr@Z_I=4Z+pTw2a&-N+?b{EXQ9Zu%^}+p(*8%f}J8R+BHy=K*'
'wev~UwFi6A8L)KKx>6ZrE?ZYr-B4D(rFL5y6Xs~YGC?b&MpbA!!9%6uqqu+&Z<Lt~f$zG@3!F1=;Sv~trfw+Z%++x~do;+&NFRBW'
'S@=oz^0X(Sqvv<p<ms2y)Yk4heO1|c>CldSN6v3;*k18#r4kx;r}j6Te|GM`t==zzY(QyVy&6ads-b1_^78GCN7JEsl#UunFJNua'
'4V7v*FUux2K!EmzpqdgyH?4W|(40W5bI+vrGlL_<NhCpfGV3h&Ca33^9KV@*L9}vx&9)tljVk4XeTR1JXg#xi`}XSl8%Dv9Jv@AH'
'PZb#bbFB|#z^#HuDHv{W6t62=nbWxSP|Z$2JD|!!JEp??*WVG9G<$qpbW}o!uVz;ZG#tZ0cZ-1gB|_$f3$<)fa?1;j=681=r@sJZ'
'X`OAILyFV-T`gjR^#w<3w(mRnU{rafX2*_w5BGpUujr{Bh6}NW8}@IxdiT`!pE~x+FlKC&OV_TetgaE)HEiqy<J*4^3P{~s1ZitS'
'-sR<6#i8ArwRYh}56{5(c$jCtFrLy<OT&yM`jF1SUEpt>iQLP}vo#TmSDd)1pKZ0GW^?Vnv(2i$fgcVY+_9&(VMp!uub*xmKvc+^'
'mOTwMy9R#RdibZ_RYj$%OG^NA3Cg^-vU1a5QQ@u*MAe6;#B|qzp$5}<exa>f63h%C^f9?-zq*@D{KC)Cm^qhTH=$$6kQ*8>5il#v'
'nYKONM~`)yr4^*tY~Fg{MCV9f&%uNHYn!|FZLi(B|H<}VKr-CDfBUxT2R9o2Z+qtg)#RD(`{X;?)~ZYD@-~;%eMV-+j+cq8z3Dj>'
'tyJA=>%CsMb*BXI0uCU~8qc2X9($~mjSLBwgb7N!V^?UplBgtvm5`I<Bwu2JNyr6A36aZ$yP^w^$}AR(^M1J}B#@9V5zoof(Y8p('
'pHKep^E~hK-bl2@4qK(+^z<bFO)M<LXYqNtZ`fy3$e!xc>hE8FW8a}fqz?7o*7Xa|8_H}u`t5t;-8VA2&g6MBgRkw{x9Iek^;>A+'
'lJf+G>fZ8PkP9nG0_D))GbxoxC$}i8sT3-^m(?>lHvW8+T3JOZ85R=BG-VTr7)T*%S2SQQA(a>6U%j2b7`e;r+n+|&*WZd;u_P`v'
'Y0K}BTd{4$@GrfY<L%F!x|zMMFZTD~gY7KE?nP(Ytv~)@(UNq0Lwj6qMj^nW)pU+^J!7+&)x<}9DxF%*8{~E(%kzB_T2;lh4r2+C'
'SbGmt&qa1-kPQD)T1+GosktdjL0&ndznill^Pe)~)*SqFH*#t$z{_Wz@59>fx?k;T40r^Wc*j9x=NI4ExA+g=T3gR9ys-Rg=NANg'
'Mr9?HR?;%i)z?$aWKwy9Ag$1;g2Bd)$;rphyDh{j60u|mzCyf4>nQrO&Ci!EA%%ZIX?Z!3L?)!*&!j9|7`N(B%89fT5aDdEPvQLC'
'KII&P2=igrxns{4GTfKA*wdwB3~t)H?CiIFBmd=<Z?+6);_-xAg%o<FQaNgTprSCDRfZNOi%zR*9Dxz$C!;;IDiY~(r{!j8IjO9@'
';NKj~KpW-x<>eLRvO+w5<?V$ZrzR(Tekf`C?!5_H5oWL3<Gs&m+K>}%J@a)_BD4KpR(tr_b~n}j<!ApeFp7OO^Od}mv|LU#wSp$$'
'Ju-AXqk*VV)vaXJ*49#GBO3GM<nYK7osvQ-DXAGUULlf-OF9a!d}U(>mGtHEJPL_S;%23!{r8+LsbEIG<Irc@w&B(zuO@l<+1uy#'
'=QKV!?j@XfkB1h$2P~2YKRCJK0;d1@!dLNMrr<N`$smD<Znq5ztfSYcObWxoVAs~tsoD{3Gswk#U48dUNhPF9?JbR0NhL)jUBTtA'
'Y|MbVwCb%pr1HwTWc;BomYz&Hur0y&<p#fswm<W*<2VlI8<_ppcDDON4y>6Em`|PhW)+@LT}`1>)6|RsiN33aP6z*}y;)bwq*Gf)'
'3{4;yn7f9}jPerFwVD>wHR9E4#U(o6>94**kU@YZXOk-`Xt^o>l9Bc1u6;Ybn4P}$s5V_SDQ+t$IFP-U{+<{1!+iMQn%A&{Bd4w}'
'Pr>JdYKTs6y4KcDvv!J^tm>)`*$*rh7=xA(Ba+(sy1JU%ua=NXFX>c<OGQ^oi%Z%I{^DT1Qd&|upISotOB$Y#v*zTkZH~w8yxy4e'
'oISbKy?)0hpCoP!SZ2gKg5o<H?Jq3sKDcJV>7m|JSpYeoRn4ka5*v&{SpAPOCX2~$lCfB<T4vech~@6&#KeGAHDWFzm6ew=Bvx+m'
')uL-fCFYVpfBh9m-C%k}BK}8KEs2XyAuL+6X}7mFoNr|~Hf;RrSN6B5?9ZgE2Yyb(xx73z$k?7zPdu{g9b1oa?ST*DPCxBBm79jo'
'zr$j3Bo%bIo?=oCRj^nUW(fx{vwomI>F-ldj!z65lwI1pr6dyRf3(v~G$4nfD@9ErAnM|;0d^^oR6rneGw@mIn?L>3mpQ?8oxN@S'
'Z!HezdgR--Zne=fnfnkU{g1<k_t==<d+*?<$!AVKZTT{rP<MyJW~gYTLKU0SYHp^m*w=KbT7b-~<vlUoN4DEp)orq#jv^ANjCA`Z'
'zwJ_KaZ%~l#WlKbE?+Jx`WjRmq~fdvrmW@XmV7#u+5K`sJOaJear=hjoaW)F!_|j-V}kS6|4o~dGfzFVo;sgjP37=4-&8Vh3YiMc'
'13@j5a+|Mb17v!ws-p!&jpvib4h6qYc^CM(<dXTaUQ-P0>#vLdtQ6VCU@@`0r0}B^dFeM69q?tw;XDTxq79t;(R$>APfVER0eIK`'
'ZJX^}6Zg}pr^Zui7MUYf-6*6|IaSpr$vFK7CRxXa!EB02qbiZ>2*#dFnuZy$thJ-4va+&N#3*j%UoJ+L*-9_hs7o#)el9C#=C8_L'
'_QzE&W+$tCN#5yeyEYtmBiU~70rNrk{R&gMj810zPNxqSU&uWDOndr1lhq*qu7F%w&7^Ql+D<x)!e~<Q8@V8E5SyNif#Uhmgtbee'
'VOf=u@-h<f-_%z~rkbLwS8dKNklZc!3gnpzGAHFXXU-mSF}vHHo||nEX0MZ)$id@{p3JM`y)U`5F+290ubg-O-P6zH=XBNeuq>NK'
't^`R%tnX|BwMJ7-m#l%uU|qfap!eD2_@n+wtKQte78}f$%RmNa@JnkAMa2m7*G0tzm((?Xx<aWU(R0(bpIedSWOg3naPHW!`*!Wx'
'wd)<9fbEOOsYjbQJYUtB!tA^cXW_gzSDl&=UvFZ<+H7)VMJ0twZ>bv>uxfwMiA=IOHoHbUG-7%>`HvCngh}6dQ^YcAMc2y8O1^3;'
'xq3@sV<r+yh*$qqbGPIYn6WF;wk-JFhi+z<s@=EVAY070I{z)f&U`r0S%$>B6zw`Fw9a|G`EP!+>F~-W8Tb>YCWSwqs}o&VKrXMS'
'tfbsB)=yNis@38qy|k=IHTtNxS2Hm=*4s8|ZM(%_*Kzdimxz@VVvX`@$xX#&M8`xDv7C6d;KJ?VS`sfe<->EUP9AZLEVrsRICjQ>'
'pOGEgi3#q=VK0<$Gvq%6dGp(!y>Vj|KJV-x+>}lE{<ZRQgqbRnw+>XX7@ds!5}oe(=tS>`Q9n8P)M}itw*9+>!mX7`Bv*+fdXch-'
'Sj=j)`573gyo~(Xw>Jx`^HUc8=kf!4w%I@uJXF2T$-MO=WJACEId#X!;d(UI`{8L@eBS7|jsKlZi+>K17XJ@wy*Wp8<|4vOsiy0>'
'57cbBNZtN)@Ue7w_)+hOymfNosY(Cb+Lk{-<<wGPb<x$5T56H<N-6P&5@IpPCIGpdTzM<|tnzYx#=`4sKG?Y}!R|d95YBm5F8HSn'
'xb^GTuJwEZ9%noIpWyS(oQoOxrFR_6zy0mf^J(~u!ashgx8|LnpAV!#p-?$`?xc!S-Z3~Z+&jn}9=G<iD$J8(PfeQVCPUtstcq64'
'6y3f;EM*fJ44~s$Vkz)6$blqMWfgnDTQ_cG#O16>KDsjj=VDI8dDqTseVFa%yKzqWdc9Wy<|R9AD_*wKH7l3Bj$g4oi~TLec>nfK'
'1AWSZaw?VC+^Cw6-_%*8k4LO6?C~dUy|DiN<k+Y|K5o+I-5Mk_>2$WP=vwJloT4TGd###?gu7y535awRRC0Ru{C`@yJvj;F+C2%5'
'ad<cZ;at7e9yweQ!`0<TJnEdMc-D0G{m+1T*L$va8dj#C-;zbhU^QWk=G$YB9}SKx3n}bYj^*L^kNWhY$zH3BJ!v%>8&wY`pFY$`'
'pPLlt^Cm%Jq_Y@Jf4WwDO;CoYgIIxhy7(HASYA%5B>!pIe?9&Bs?7(Ij_q|ZBMAdYczuHRt#$4fxsX<Yof&!5)0ui4e}Ikey!ZY)'
'4(3JkmlFsV8~EL4TP>oAk&)4n33Daiz#Z*=FxaY6Kk72^*v||mnNU1A{_uf9`lt)OkU62N0M%)&jDZ{u6EYZAi4FtIrI#zJDl78|'
'E6${^O13j6+NVy5NPzojtLvRjoX1{JFXq)#u1vMXjNd!_yfQs61)tSW&+Wi;S#FFz>K}VN@w7#uQjU&~-q*@HJ6bgjHG^6W3`-}U'
'3_no7_qyP`CGC?`7L`h)t3gFXD&Z(=t`OaJrGQdV&d$ewa3Ot-o!P!C6yZe9(Re%#>Y11kJtw;E+5Uz5fp5p8HU5{s{Pl0%etW~3'
'4;Q_@JtZZhfOSW=u)FJmp?mO2|M;T`lTi0)%%oLGx>W{YLycMA0K>}3!Qnv|zTFGwExz#33{oYH%xWqkmX%cAQiGsTT8;pNutP4)'
'EF)8R87a$uTy$XHzJ2R)_SAr^wXVl)bw9%Dd}h~yh>TX;YJYczI43vpfO*}fcfZI!l>M{*;fFfi>2A}7R?)MOk>^h)hIzxi4>XO^'
'mR7x%*Kk9nfMM7?(Fd6I-}J*dAIv*D$!5}N)ohWd7(@#4P30A08PUO9UY%cXvyz;PPsvXI4Ai6R*G;W9JYK<e5!&va_1;O~)ni<3'
'W8U=6viV=;4z#ryjr!rU1BQR?Y3}PEd-8aETs7X-_3R$!zQG{n)&Er@luD&N<E_I33gh{HO*TIB#$*?b4m@3^E+JNcISWI18Kgl{'
'MFoiN6(n}{Uuoq`d`ecvoA18+?gpRRv=eadH!2;gYQMCfAN0%Y@%S{tymQ}@hpnwfYl~SAKRx|-{e>Z!rFUZF$@8&ikJ?P*6WSi5'
'rh!-gjZ`Rx`OlxU4)rL^c_W5weBAZP$(s}kjYg-bi?5O@D@hDdd4-d?yiAaJk<7_T$-x8WO@5eN^{C@MC&!sbTLJBL6P!JlIH_%?'
'q4uOdFzWTDZmnL^{fCFj^L_d*>sbHz$n%MQdGEyJM5ji`udgfM35BqDe5kFzThW>~sLjSNy6|k=QVNP{Dz&ERQU$;yGeksWF$4Ud'
'kjc~q_={XZ%JsP2jyLkW`k#re^AhV^Pm{*44w8BM<|R+{DvhxdhMU#@^O@?xkiM&XaO8RKljm)U5#-2!(=9TOOb`HO?O3;|-=Z<)'
'^ystkt6tA}{*1?}rO+r9H<e!_s6ZYimE{$rLMmXUuygUkf-QtaduC!r9?{(B!|eSUlZW^b=EP4|oa^Glk`^IPr@cNY|LcI>)YJ0F'
'`gEXAsvmhaI?~l`X;EHW-XMfkx+ks1K8wPbi7;<jm_9i&R8vbStD;pfZeOjeq*ak=3L+@4$}d)t$>b_IemiT)^%cAKxS4IetM~+u'
'V#sle<VHuT3yS&3<^yrpjeMC%CNj%vCgDsA@Og{X*w#JN(l>fv)oWE5v=-ySdKi`sJZ>}go8@h1tbjQ={oL5dsN@d4l18Ca+Mp||'
'Drs;@MMc%sg31bV6(fJy-(ER$aF-V|64ItHJGFr@A9rcv7r*fHl(S=RUDDz+9ql(^wF*8nDLK~!Ywq_e^ahPorD01AAeZP3`r$kt'
'42z#X(X{pH<=Q-%;^#Y37GLOlGV-jXwu%A@stU&4s}!W@rV7g|$dvrQ(15@>pAo)2xE+)mdvG3G#lduHy)Ccc+~?=rca#OmoO)u@'
'lFaYS9dKjLs7iYmHg=c<T8&f-bGcHhRiZKI_4)@qg$8~yDs3CoXpHC6ISWp#S@_+T<Nc3Y=uE&&sUqK0myj!f%c=DhlnPe%-^djg'
'|B`XYc6n3q%(l5zBF^W@Y@F8^M0Nx2K9-c6_Q9er9!eSKdbB2y#?mU5!a%=*dZEgymufV6kWFA=YxD51LO&qan=Z|}^Xkfj%U>_('
'>$gsbXcQ`?s;Y`yqa#ufpI0)em2}q9`pS#>Af+rlbkfCaFWG(t3Q!xf?_>noC3Ez|jLh!==DkTLPNXKkmwvjZM%~_G%~A~itzO9G'
'3F-xnd{e6sq(4=iP9zt0bw9Q!^dJqklCk7@iw<siZN75M@OYR@VOCSCs;JdP>KZbYN}-j}Xw*B!^XjkU=cZ-6@h0-LC~m`s4R&Un'
't<Vp^jNEPL5$o*HE*`l?_oMY5)za_Z-o5|xW2vcc;?tE)x^pdEHTt{h^;|Bup`k$_whD#P#zvu8B^4{xqtAi1ho!AXAyhDLVM_9r'
'bFzUJ>x8b6#svA0N+p*lC8R0}l?IGjSN;~2nTyZ3K7Y%;!~2kaxihaIE(7YAstr&eA3pBI9B-e=BGs!m^Ly_d`TTh5ve#deNrrQ}'
'?%!z7spoR+%#t>~ph3Xvl)-wzeNg6U^oqy))>i#%SxXisr={oUn+7!9V-j916Ci_$I+3R?rh}@Qg=`f&pRK-w&&Z66d-J0Y-rx29'
'`x`tuNo&`xck~E+n1P>hxGA@s05z@k*_XR(&ymzO@|Fq3&$BJ&8_zNuxOE(E1FwOnkqR1W)g4l)UMn0_kBrIMgovNp($oLj^0c&{'
'=hX9uwfcuW;#ww<2ZBv5(J@H1G&YM$qt@h}Z_dgX_|=6KClBr0g~U2{QEZ!2c`uaM4kc|n>}EzDH{IZBgRFHvOd4-z-U&3Fi6>O4'
'2EI2NzrXhimt9u}n7Movho`hC<*>>CYs}pv&l~lE0fj|rC4h-dTFRme7vZKsdCP+)A(L)nrcp_yqGlSEF08)^ej?<tnE%MSuyXI`'
'yLTaP#Ky-@?Y+6r=mH#s+2ii4c%ReV@gD2*Z|~f^Wx-+s8SWNYns1*a*qFHuY$Ze8*({UGVXa2kr5qjW7q&?{h23K7nsaAT($W@R'
'Uu6`H>ZL<NA~6d@JSx?$>Lz6wTc}_&$@%lse|okm8^8JBP7gi%S)Xuf1ZTT@78mb%SkQJB$ks%)C7%rr=J($}xHvP7a7Xg=fA?sW'
'*%}UuRabjc)YQ{u&?+^E$s0$MBNGO=P1OPqat2qm<5Sa87hiuxFEv~FqNf9mf*<HqhfxY|>XZyItl*T^Dc*YgVHP3jvz@keHZR}}'
'xOE<Ej$J+phaKmwrg+-*fCl)l5av&JuUVS?&)Lep&btE|Ws#6arztxJ`V9&|tCFi!Di}7JI(jEyg}y~AAFdloOJA9mn!4<dsp+tI'
'(7><^>BNm}x?R(VtII_ls#^*<kI6UZrr`1WKiz3tXItlcXv6n)D_o*;Z;z*^oqaGH^M-ZyT=>E6HJLfXBhA9*dk^GFC7EFv?lKq+'
'daYI|m&$;_a4S68KU}X@nB}TL?jYf{l_{xd%imgdUQ^fJDrXP<U8&&JGM%ojtzwqfe0N{T;92sv{L9Mi`;P3kF?+2w;Jg+BS37!-'
'_MW-#YMbjQnLQ37%)i~SeExl_Ne`>;{zIhfQ1@6(Z2%e3gcz6%mbMv{{iAx0NjfBL?&J1ktimU!rLA~td2anJ#y}fSJn%pyXRw*o'
'z|%~`SS<3Fc^5{0%v?gir(|s2yL*qL$Fa`;@jB;PP=dWJ>g;^Eka3Rd<-sq;+nL|~cv-r>%cK`7n<n|nah<l+)M^C4Qn3giONFpe'
'+16otEUmYS2gJrfmO7V^3H-d}JU%OrUu(8#*v;Jo0tF91Q>$&nEEbzXFNbn|R21Tu#w|}h;$+6T+ZO9QwyxTvvF#4Y<B2}q826()'
'_C{3vYGm&H!HzYr{axQGg=K)b>2aH>t*uS30SOS85SYxMP(AIoN(ENAMQ$9(y@lWM@uAezwDdeemXOQn(ZlSHZk-tBvX~ApvwmQ+'
'>)3qZygWtLg0peQkoTHh{oE;YSl6m1(%(3mh@|)RPUa1^$YEzrJbV~wM8*I5*T4V$<^xHqGKV#6nd<JOv}wSgl>zti`FsH|VWUv4'
'7aCf7Mq#1cXizCyJB4}p<qNi?r6t8>9?H#c<mps$DPv%`Nd<GNtC@7WpMj?vI6tuX@WQ3@GE-BJ?{zWTS9{!R6|U`E2-s0%KhnoY'
'ec@Ff;XF(3b<Vx<E9ZT$(+fnCigq&{WNlzP!~|k7D3TP`QA?k&!KmnLfO}io(sOq#NJ~pgKAuh><Z1*p9b!HI*3j^61uUpz0cblj'
'hXZN=vZC;3i?46`{Ft+6=i80(SoyYf%mXmn+c_SCc+cJ=M~)s^w)8vY{~Fhr)foZ-a55i3<~K^E(nhJ_(bFCU%(n^#*l=I7H9aL8'
'pL!xS^~B0=@P+@%t5Y^hV6J3%^p;d3W-zPm$gEl}r(Rf}d#5WcWAS0Y?CdMza8sG>eNn{G9?TAn<NThN-nMhko<my>B`rF0@Be5m'
'=J{f~j}d01t09$JpA6lv7s^aBvp_hk>QB%7VliM&OFg;dXX#~k>VD{yN%<V*&=6m&lJZziV{<s{i+O}c_@yh40Ok$reAXtWzDJL<'
'GbgNfU3}v41eW_20Q*Pt&bA##Po6xu@a|A^mpM}+up193x>4FF(~dlRAZ-xpwXLvJI4tW+Ka+FlWNI=<D=S{hD=K7iCGAqafGc@8'
'B#;OtLUyek85pM^lR!>cfZugw=gtj|n&0NojW~bITN6G$o|x!=ubL0D?L5%_{ri&_|Jb4JGv_FHjRK*AS=cDocXdCvfbe1B4YOgz'
'uykb4z2EImwb^Hjeq5-iuDjK);x_V`lJV{aL4#PxX9MIq4q#>q+j0q8mf$zp_D&(%@KgG@4~}mAc*k+i1%2mK-Jy@w&U<li8*N{B'
'fA8+y$;&c-YU^qL5zlWF3xxtC)Cn5(8e{Lk^9HE^ZWZ1a$c;V1k>8pZA3JWdlbPr4WvgH=<G!?^f%}7ayk96|H^8z+E}P8-BbdjR'
'^6{&__-HTivt7rIWwnhS*Fkvr`QuNfGRM1vqkHR;?F-0EB6-DI_qr^)pO#4YAeDfOA`-&}mA>o#gtA^JY?kU&GR1%nw*2nGp(FNd'
'XAWd$Jv@KQpkXT2LN1@j;63b9X=Qw#Pzs_AEad}kQO26|#Yc`g<FotZe1bpbqf?pfwcUo_Z`j}=dmHmkP{t&$yl}6_qWa@Gp`;N&'
'%T*e^UaYco^$gVu1+eMXFjt|~Srp>!IjJY@_GxCisXNEerL5^u3OPLPt(u-egP~0U94tmYBoKWX@p0EzB)OPfal_5*uBx~0IC|8d'
'HXL`9#jo~e-nMPe-p}5ARo87%pB|dmgwz>g3HYHgsm&80e+!#6%{rlMSk$Vg;&ajt*lkTV{%XtJ^ZahLNDVjec-%Uw?t!IMBUgZ`'
'TiPh#^Em1q8E2DE9&_hG&j{@^3b%gp$tUjSzvHa>FMr{DJMq`<Om6!gz`W<+yRYi{TH5D5INb&ujWh{BbqA_atxzmh82C@6QeBHm'
'rTr5=C&kH}b1ciOxPGU;uen(SBU0edMGu-R8ktlCe9RZrb9+{;IluDcu_H(9Yi%|^Z}h(2#Lc_|VfGB%>zuIyVcy{LbOOSBVBdW6'
'fVRERa_<b>h!k|7bXIk@{JkCwNfoSnP^apYwn{a51P^9B!79;^q?~STyGSqKaX4J|&HEiqMkV-YgaUqjx8;?L`3sP%8(eE`9`%Oj'
'e8fHmoql$tM*Hbr<X*Ln8#m%y2@~h?^ZqyIcML1c=LUz)Xaz#45|sNIUCSsJ{Igu6dZrTs(f0B+c^TO$Nk{f0S1BFLArNS4jzAA{'
'ES);OlEb~lxmC-Q_BDZNuL2B4*sT9Df8o}{$L-9HeCJ-8a2|uOXXcNAo`Ir2!QnjrV9qKj!TD9^uOZC)-c0X!sL-8*P3^BV$)qsQ'
'K}*vR7)(GWZ9QX3wM8s63!1aCGE!1OutN^Jre~)VT4;4LgGAIas;rmsxLgj0!=fvPlsAR^#(s5u&MR3NnI}_^9kZ`%dSpUJA%Sxg'
'$BFhm+rVt&(4ixoeR<sWEgS8RQ@CmX<eb=ngXtaPvi3jbcA3u=Xn-^{&Dsui1MsrmpdIZO^$1{CC+#BqJQ);f;D6vp+}&jbj3zo?'
'YLE$9{vlxq5P5JoJa*xYPIHT~p4*bnCY(5zmTJ486%mK+cXTi&*q69n_Q~-RCjj#&iHWWya-7E>(btgsr;-nTVVMwHzQYS!hcn4i'
'vD~0+HuEGv7+T{%pXR=}QLb!ODwd}&PIcO`1$h~ArG#70*J}jIA!&nvZ}T*V%Sk`i)Z8HX&)4$tE5Ba>zSYj`jvns6yO~d%ut7T('
'niCw}-soWbc*l+%A1Ao?DIhuJ_<`TGOv=o6)9_mB(_FSpE;5@N#4@Eu)ny#*RklbKa<!~EfBX4ECqPw~ihPVa;;yF`s#-)`exp_^'
'lniL4LLd)NU2(bmdVJ1*=rXhG@mqLtUd%4@Wj<<SK6=dgZ9d`A$(-oHeC$9RVAc(%;*E-do@SYPSSOGIg=kH!qmP@r#d5jEBGwbK'
'(vuNn0CDv5q|`UB&nwh)F!+4AR>N0zXcf+?kS~(z|NZs6dIe!i<D%5mBtOiFewh>Z2Vh37wf6jk-Us&S=0#?}{8KI=9~K*0%zbJ;'
'67RtDuzPI8tdgi;ty!vAvn1~G14&8y_anQNPo}0V7|N&@HSs_|S85eHomMZCHX_A0$b%x0piwL%Y{_1fnsoA?6KyZnI(|<(l3m${'
'k2>H1b1D?Gn8hq+F^gHuVivQQ#Vlqqi&@NK7PFYeEM_r_S<GS<vzWy!W-*Id%wiU^n8hq+F^gHuVivQQ#Vi_zjWNfV10Z9uG3KZs'
'znsu7qo1)aA@WPf{8B+<UqW%%cwa7P?CivW!Px)yLggG1GzR$#<M<i#;*dkAIxsG?kw@Fx*wFoq@nFU{y#1n(gMoIq*4LnD3IrRH'
'I52@Nimt|bxEcz=(U|G5Ux1%ygvLydjCm1yo`D%NgGCJ)3Lbh!W=!;@F;nQ6i8wl*#!ev)1Z~S4n7N=1cS$!hb1)VKb-2|G%@Ct8'
'a|qfiI8WnfOt2PlXdfj{<7iCq7VRN8jiN(=#zdVuT;|9++e^;w5E3SDbeN&(1sysuCgP#a(Xqn@aP$nhFUoFqGS3k0=8!V{55TF+'
'7z{Lr<cx*<Mh#zP2ns<K5r+0nCjq4~r~K?E5Bdwwm^l>e0_geWV-6n~ik><GXYN@*N39kO&>anK3_?*W?xqaG*%tgz6sK6h%wU78'
'K%+P<3}Vt9L@I%zJd>TdPY{weqS;Lfy5anSCn_#x2t7YXSJ7cGdvHg~&EX3=>K&yJx}wlrVxDPjVp?eEMKMD&LPJ408j5aO2}aIy'
'p%IM@Vi_nT=%}wx1OYwAn1c&;&`c=>^Wx<U1)l+<<!X1A06PojDWzysOK50TexAw<MS~d%M$OQ4YVi6ND0<omXKfGzd92?<QA{aN'
'P`P_9%m^VY>der~!t4&sQ3@NuZ2WRLGl(q_5q7pmi*aUXDEQ<Z@uppnn{%flh9G}|B$7EW1m=*YhUjy9H1~sH4rSrW0gL*O^jxe8'
'au5dPU?_s!4s0lX#>{5b%`NRnXk(^b{lU+<{SQwxr2)BCHK*-wK(i-Cc^G<Rlj&x#P&mA9eV|?(P1k;g{O1xV>aO;g1qNPA2~QR%'
'2N180SAZp}P@7(nRfo@v${+L8`E;1jsAcVde#SsE^}3)atHZZyo&r5h%?Zs491TT#G5ZV9)6PX^1&vbW9Do^v39Y*yC1|hNi61{>'
'P&bss0R?2nM1UEUQ3wU_bI>1ol#`)X;P7U~LLNOKlwBPu=D^FC&<jO|uv5h0{-t0jp%*X+r{qCTZJ<<TM1VO!utu*kLOF0?r!f18'
'bP(#%4n;phfrj85i_n3!fki(yN1|uymw9gHZ}0hRNMQq-rSBu`=UI3$xJKUGVTPit>Hy481c*_C_L^&9F__4WLiCxjVd*)V8%nW0'
'O(iIjenz<y?P%UX5Gvw;A{U~kY#PNvsO7y#`Pt7_bM%xO(T<Xrt0RewVspmJ)0nv~4&R;I;0IcTXQT$9zis^yW{!k3uqY`YddyS&'
'Jo_Vr5uJadtqmttpeh^X@C>2AJVP5B{ge_uvu6a3&{TGco5R$zH<I6tVi?rrj72kLL_*LrF+(ADY%wz~@1r1SXa?pmy8-C8bfKC3'
'9MZHfsI4DiiDT;F(lGTL+=dmjh2g~<@}`0S9z@a6*qQtsqA~)rpm(@p%E@CN=8zVIrp*>8s>A!xv7a#*VrMsaW|SN~g*o)yNI^4W'
'P|7G!M704$hdJc7fAD%n3)(+3N`6Lf6iyqTAt-Wj12u7YGee;>2ONXwrf+}Z@D?+K3E$D^PGtl7d3MWgfp%I(MH@42OA63u^6zO('
'q?sX~0SJX(*+qrfJ#U6kSS!IqMbEQdNA|C0l&6G#nW50-JZ<EN_|$ubmI^AfD-4>=(I9>|Gz5)i{|oZIB578{n21Ja-wjnL+%@Ev'
'IRbumZ%@L`)J~ag%@M)XD=2I^V}eZH=q(?kz>Eo|e1;;$j6sh%Lf0^0r*8h5-Rhd(tG6S#wEzV-`%i^)nmIt#AE8}IsARz){Tw;w'
'*{^cX<miYoW5PMiHf^wjpvVP|*{{I95N(99jlf^Y5uuHNs4+)R&VHC@jSbDP<c6x8u>pcJ6n3<WoSQwE!x8kf**j8ubHfs}{Zop9'
'o4sRQc$<&>Ot8?eL;W$Mdd3kG1wV&{>~EWMRJ0MEID8clshdy&>pA?6Zd9}p_Q@&?CJNH<j&<SgTlCp16G3K&pMB08hdo`1#FX1#'
'+z5NK8Ya?{!6{=fOgCc!N&`aO(J0h(GX!V!1BZPOqQi`d5;GR-UPTE*8Qz01g2?`v!*(<#lE{$XxB-P3p(Bgz<>!})*_~6MFpwP='
'jznfrB9NcMzaj(^=&gzfF+<_s)e~^m5HV)g34*ZZvC;K23TIIQ{GULP(*_h~&<MOS4~jypoArbcf?l>U81PI@gqX1?08ev7EMjpZ'
'Tsa5wHtJ&#Lh&$OblmLG84WLUPa|h2^2~F72zp$4kAcEhv;Qr~k#V&1KrDpbNogo@$R2mhU?O8s<e0;cbWpUAA<vu=?#k6vatMMV'
'=4S^p3L1tY%<Ekwp)dj=_l22I#F?>Bz@jYVW<m7c7r>y=;6U#t)L@vg7<7VNRG>WzXcUqN6cuw-9H^y`=s6nm@-ffhR2^AnC^`?J'
'p?WXG)P>ELff;)Fm@&~{#-hy(Md9Ui2wmnVj6p1fK6BLaAQr_ddN5IPGZsQ6&_zWYXvd9+Gh;nQA!<=0^1%-ESQqJcggy2Aa!3Q~'
'>E@S2&seWRSK%~kqa5teWriYL^<%y7XhF}<k#qE{?izxi{}-7dOavozq?n->>}M$0h1Mu#mDw@}<LSu7jR^S}6UjI7Lf3O}4YCMl'
'?~s_GV6U2qbYT~2+z8^iTWIbvL&1Glbo$Sz2pWn;zaZ2x_`(Mvgbjfi3c9l%(PmOe^OQiF6#WPFXlNtoq#Vps?~(O$$nkj&XagI%'
'o}s9|)(~bMgn}N0(U}gS#2keMx6o=NDEPbW=9-@|FE*`2j5#{9m5?gTIZ{MJ!Bf0wMZ2IwtK?sF*$)NF9DIa^<_xoko1qsg4JR`c'
'Jo8*wz6zBYdhyI5Ya^JscQhulFBvoT{}1LD-Y|#+b5sI!NTC4p;v+{e%wGRNP=OH>o%jp|>oyEDL#H50%uomdo#symMK5q*X6ktQ'
'I68=?T@>^Tg*2jOl5}Xy{};*&M1B'
)

def load_particles():
    raw = zlib.decompress(base64.b85decode(DATA))
    pal = [tuple(raw[i:i + 3]) for i in range(0, 768, 3)]
    idx = raw[768:768 + COLS * ROWS]
    grp = raw[768 + COLS * ROWS:768 + 2 * COLS * ROWS]
    out = []
    for cy in range(ROWS):
        for cx in range(COLS):
            i = cy * COLS + cx
            gp = grp[i]
            if gp == 2:
                continue
            col = pal[idx[i]]
            rng = random.Random(i * 2654435761 & 0xffffffff)
            edge = rng.randrange(4); along = rng.random()
            dist = 60 + rng.random() * 220
            flight = 0.95 + rng.random() * 0.45
            curve = (rng.random() - 0.5) * 220
            jitter = rng.random() * 0.5
            x, y = cx * 3 + 1, cy * 3 + 1
            if edge == 0:   sx, sy = along * W, -dist
            elif edge == 1: sx, sy = along * W, H + dist
            elif edge == 2: sx, sy = -dist, along * H
            else:           sx, sy = W + dist, along * H
            if gp == 1: launch = jitter + (y / H) * 2.0
            else:       launch = 0.4 + jitter + (y / H) * 4.2
            launch = min(launch, FORM_TIME - flight)
            lum = (col[0] * 0.30 + col[1] * 0.59 + col[2] * 0.11) / 255
            ch = GLYPHS[min(8, int(lum * 9))]
            if lum < 0.25:
                gc = tuple(min(255, int(c * 1.35 + 30)) for c in col)
            elif lum > 0.55:
                gc = (255, 246, 205)
            else:
                gc = tuple(int(c * 0.62) for c in col)
            out.append((x, y, col, gp, sx, sy, launch, flight, curve, ch, gc, cx, cy))
    return out, grp

PARTICLES, _GRP = load_particles()
BY_LAND = sorted(PARTICLES, key=lambda p: p[6] + p[7])
SPARKS = [(random.Random(9000 + i).random() * W,
           random.Random(7000 + i).random() * H,
           random.Random(5000 + i).random() * 6.28) for i in range(90)]
_font = None
_cache = {}
_bg_surf = None
_landed = None
_landed_ptr = 0
_last_t = -999.0
_dot = None

def glyph(ch, col):
    global _font
    if _font is None:
        _font = pygame.font.SysFont('consolas,couriernew,monospace', 5, bold=True)
    key = (ch, col)
    if key not in _cache:
        _cache[key] = _font.render(ch, True, col)
    return _cache[key]

def pos(p, q):
    x, y, col, gp, sx, sy, launch, flight, curve, ch, gc, cx, cy = p
    e = 1 - (1 - q) ** 3
    dx, dy = x - sx, y - sy
    ln = math.hypot(dx, dy) or 1
    bow = math.sin(math.pi * q) * curve
    return (sx + dx * e - dy / ln * bow, sy + dy * e + dx / ln * bow)

_cell_cache = {}
def glyph_cell(p):
    key = (p[9], p[2], p[10])
    if key not in _cell_cache:
        g = glyph(p[9], p[10])
        cell = pygame.Surface((max(3, g.get_width()), max(3, g.get_height())))
        cell.fill(p[2])
        cell.blit(g, ((cell.get_width() - g.get_width()) // 2,
                      (cell.get_height() - g.get_height()) // 2))
        _cell_cache[key] = cell
    return _cell_cache[key]

def draw_glyph(surf, p, px, py):
    cell = glyph_cell(p)
    surf.blit(cell, (int(px) - cell.get_width() // 2, int(py) - cell.get_height() // 2))

def reset_landed():
    global _landed, _landed_ptr
    _landed = pygame.Surface((W, H), pygame.SRCALPHA)
    _landed_ptr = 0

def draw_frame(t):
    """t = seconds since animation start (negative = waiting, black)."""
    global _bg_surf, _landed_ptr, _last_t, _dot
    if _dot is None:
        _dot = pygame.Surface((3, 3), pygame.SRCALPHA)
        pygame.draw.circle(_dot, (255, 214, 130, 110), (1, 1), 1)
    surf = pygame.Surface((W, H))
    surf.fill((0, 0, 0))
    if t < 0:
        reset_landed(); _last_t = t
        return surf
    if _landed is None or t < _last_t:
        reset_landed()
    _last_t = t
    prog = min(1.0, t / FORM_TIME)
    fade = max(0.0, min(1.0, (prog - 0.12) / 0.63))
    fade = fade * fade * (3 - 2 * fade)
    if fade > 0:
        if _bg_surf is None:
            _bg_surf = pygame.Surface((W, H)); _bg_surf.fill(BG)
            for cy in range(0, ROWS, 2):
                for cx in range(0, COLS, 2):
                    if _GRP[cy * COLS + cx] == 2:
                        _bg_surf.blit(glyph('.', (196, 92, 34)), (cx * 3, cy * 3 - 2))
        _bg_surf.set_alpha(int(255 * fade))
        surf.blit(_bg_surf, (0, 0))
    while _landed_ptr < len(BY_LAND) and BY_LAND[_landed_ptr][6] + BY_LAND[_landed_ptr][7] <= t:
        p = BY_LAND[_landed_ptr]
        draw_glyph(_landed, p, p[0], p[1])
        _landed_ptr += 1
    surf.blit(_landed, (0, 0))
    overlay = pygame.Surface((W, H), pygame.SRCALPHA)
    spark_a = max(0.0, 1.0 - max(0.0, prog - 0.85) / 0.15)
    if spark_a > 0:
        for sx, sy, ph in SPARKS:
            a = int((60 + 60 * math.sin(t * 2.4 + ph)) * spark_a)
            if a > 25:
                pygame.draw.circle(overlay, (255, 214, 130, a), (int(sx), int(sy)), 2)
    surf.blit(overlay, (0, 0))
    blits = []
    for p in PARTICLES:
        if t < p[6]:
            continue
        q = (t - p[6]) / p[7]
        if q >= 1:
            continue
        if q > 0.07 and q < 0.85:   # trail fades out fully before landing
            tx, ty = pos(p, q - 0.07)
            blits.append((_dot, (int(tx) - 1, int(ty) - 1)))
        px, py = pos(p, q)
        cell = glyph_cell(p)
        blits.append((cell, (int(px) - cell.get_width() // 2,
                             int(py) - cell.get_height() // 2)))
    if blits:
        surf.blits(blits)
    return surf

def main():
    pygame.init()
    info = pygame.display.Info()
    win_h = min(900, int(info.current_h * 0.8)) if info.current_h > 0 else 720
    win_w = int(win_h * W / H)
    screen = pygame.display.set_mode((win_w, win_h), pygame.RESIZABLE)
    pygame.display.set_caption('Murugan - ASCII exact clear fly-in')
    clock = pygame.time.Clock()
    start = pygame.time.get_ticks() / 1000 + START_DELAY
    fullscreen = False
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    start = pygame.time.get_ticks() / 1000 + 1.0
                elif event.key == pygame.K_f:
                    fullscreen = not fullscreen
                    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN) if fullscreen \
                        else pygame.display.set_mode((win_w, win_h), pygame.RESIZABLE)
        t = pygame.time.get_ticks() / 1000 - start
        frame = draw_frame(t)
        sw, sh = screen.get_size()
        scale = min(sw / W, sh / H)
        nw, nh = int(W * scale), int(H * scale)
        screen.fill((0, 0, 0))
        screen.blit(pygame.transform.scale(frame, (nw, nh)),
                    ((sw - nw) // 2, (sh - nh) // 2))
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()

if __name__ == '__main__':
    main()
