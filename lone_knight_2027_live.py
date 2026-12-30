# lone_knight_2027_live.py
# Knight in poppy field, full ASCII art: particles fly in and form the knight,
# then 2026 -> 2027 odometer roll. 365/365 -> 1/365 WELCOME.
# Run:  python lone_knight_2027_live.py
# No installs needed (tkinter only). F = fullscreen, R = replay, ESC = close.
import tkinter as tk
import math, random, sys, zlib, base64, json, time

TOP_OLD = "365/365"
TOP_NEW = "1/365 WELCOME"
YEAR_OLD, YEAR_NEW = "2026", "2027"
BEGIN_LINE = "A NEW BEGINNING"
COLS = ROWS = 64

GRID_B85 = (
    "c-qx{OR^+6a^zJgq;S*81^%C|&D?{+d(`o#9A8s4^N5$#oW(4%MH&^)!^0g=sHv$L{`<fG{r~*?fBl>9^}qft`1sfV#PC1=^>2H$"
    "JfrCu&0@4YqtAbe^^6AR%+cqMgXhuwjE-+>Vl<kc4bOEek9zal?q?g1HXco9v|FRe@%=tunY<W%J{F!oNcZW?hZvrFNaEZ4bA|Xk"
    "q9ne}_i<By{ZGD6Jp^|~Bac=ZosS^$b;q}jJ1b&zJeWdv7Q*<k&vlbIn!nxIe2C9=vv@jl+Kgu=-jIK;5DJaDa=tS2+!@a-ShGZp"
    ">bDuqw`qUdnUgRY&uHM;*YVqY@5W5^J)hT9#Hc^(?LIT##udVtDq{4xq<j8T5Z~6G>$>MZg(gPR`GMjdS~#QP9-6a8Yd;SoiP2_`"
    "mNP2wq2}}Q!rvUNXEgG!sQfGPnO5@Y4CL}O+TEF$;`#P;mQ3c+!f&&ld8S4yzvE!N<N4;*ot^uI&!!)vvcz9C+D!CpCW5Q^+s)_D"
    "-}eB8zcyCeqtV3bc)+LgiVd_j=c85FHzreOG|C5~3XewqY%)JP?yOngHqpMCSe;GubYJ&?-$CX0j=!0Ar#o8sNmjl>I8Rbtp)z`Q"
    ">$-CZM;<K)*Au__@irsv=<~Dg3j=w>-*{eh;I+y4a8Vf$=Av>V+|i@Wyh3}u?tGl>>*(DtyoqvZZ;964GGDa%Hoi0QbUZ)FIkg%4"
    "5|1YHv;7O7Y+n(^nH<r*<Bmc(XYHorS4^7M=ohPZJW*M_i+r9#Vg{W|OwBx6%voLDcc&jRbN9}m+dGSICO>n$x@}Ze2ouhzLYTsz"
    "y%?nsCK5h;*aKcrIq>M1Aenge3)1$(%oYC)jFaac;Inrh>ehatcZO>146&O#Lp65>M|U=-xsA%%Wahy_<@w;gv*K#76*;SuIhwzY"
    "+Dxq9V2f4&vx@aun;UhLm+)K{yOTGs&>0EpPneisL3-C~=5>F_+QRF%eTb-ZEZzCe%-#R;sO-MRE#&}8rG4`Sl^gF_$%>r>RtKIt"
    "(VS7y)IjXdrk`N-$KA<h#nsd*`g?R6_+2CuJ=JKlFm+xx@~kfB3eNm&G;zItRYtO@YnZ5f88jem-5LlWZ9Aihkv5SIBbd3Z!$`fv"
    "?>p1@Tlm{9+Bc3QiWPOt_@Y^(a%Z@)NLD*9KOM14CsXILub_76X2t={+*|7V71XZh`MuS%7e*6HJkM&SG1*baT>)lX2+#M<ooMos"
    "YCg&M6;u7c%-ZZx`)wv;y$Sq{HYzt$d8%eSRKGIlWMXyRR{(XUm>S4M<!`+DEt2qNBoTj8D_+FQLPQv?XPyNUY121dLyS7UhiL86"
    "O0}FbRq54N8BzEfOs<@GT^v*f+_6WCiOR`bS>;?Ie!W65@xi`=txSKw-)iD-H@UqxmH%L(eSeP*6z=5rs3Y?)F6L-{-^t{jH76;L"
    "jt7&>&w6t&Y~~&tc|LSAni+5!`B&KZ8_pY2+8{@Ob9F1m6iiLGe^HaZkG3xg=ikNOVk-aD#8hwU8aDpgtT=yB$IDm!A-uEKX5yK9"
    "N7`l~q8^Q}qw39TPHT_G-yKaR{^oaOx|!-h{fZ?v()KU8x@hGKwN4NjX@hwW#k_|P-{yaYh^AKYas_*L`mp0fQ-?|BGfO7Qm3PMf"
    "ebiR-<H1xls!%zfQFUjX@%PRW{|$d{rWihJM-s(E+F-_zwqh9WjeKEkZ@T9PR8FRD<Vl16gum6wEo$_1@0`|DB{b6BJY@M9r?p)X"
    "{bx#!?P<8m-glG>U$D>qZ1{$gwt66Tbd?`c`eb=mo69@y)UO=zgChGOSC@Dlt2OT}^;RHw`iATFn*W+FOpJ2XWSO=XrM>gM{1suo"
    "ji%qgsATCzn(;?77RlzWm(4xPjxYRc<`wp#VCr1XntgK>X48veI$tKH`mapa8_}(;LBApG#i+<Rz+`4qqnS;0CZ{cowEdma+L+2d"
    "kbW|mI-{VFw!AB{rh`If#Db{^WYfn~O}|k!71?59-$l7(UZJqkkj<Q0H6!8vuGZCWdf&3Q@Mti(TzuzpjI=M&;y1>m5HXr@tQu_="
    "=bE>wBH{XlpDEsFkNTh8Z!mvbe7}PGnUlmEeZgOw@kdihKQV(+rspW<Znge<xo0<(UKQ&p{WtsuPqi`C_L2H`^`O4{#OiNw+V8#<"
    "_l~s6Uy`o1$MQ62_k!b5TPL`fnoJd?eDPqs#R0`+r0v}eP*~x-3Q_r)0_T5swEw+a{!5(IzqkzI&p2W?<Jg~#E(ykBc!~MWiwamw"
    "<T6KXOr0WwJ<754veo_U3eH6EZjLr{)K)|D``)6kI+=Txxd$v7_cO<b9s4(PmSj^aj%J3`#%g!;YL#nNifl3SWa&Ms`yndZ(QPnC"
    "ZHH@n_fl2n%C;IBO#bUG%$Sb5YI5*m-f#KJNN@Foop<u45*f_+IGTRX@-qc4n%Jj2r``0udb1+p&gx)(R^<*<+->r+i3IUSNH9N}"
    "P2LxO^x65i@{jJp#;BK3|GT3$PX6$I{X71apIz5RaQ_>)?%&@<GLbg?EXx(m{ms2+xw?hm_P+U&5v%X`%N$1Q5Ajuh2+S%35;PNk"
    "o2ddOQ@!<HGd8wkDVUn>x4N0{qqd&v-(A<_c>c&Td3RcW{O&F-X2zzN-XuHE>%X~6Kh=o!ccu_|wJ=W3m1Xm@AC881B&g=<R-@D4"
    "^&{-N3S8oE%g(%q_OpAiKkLoUei$wP|BQy;#orICIQ>ml9N$^7dq>)Au7J$z%|_a6GTmsZ64CM=XurmFwVS>mjkM7mwcTS%)4jD("
    "?Q1L@UVYG?9NM=2kQkNC>NQ=r*p1OQH{pluZ!}$?9Ce5+ZQ!|6e>TtTNX^c?w%?6z^N-NzMP0P@$zY<Vjff_4%_kXXRxbk2SC}-z"
    "`W1TA{Oo+R>a)!pt>&+=_lxw7;QfCe!9Q@?-{IBv+~K%ey!rT5E4Df9x6$<XwBnWAH+N|@&+@xF&(6xFcP~mcQKNokZQjgkc&h^G"
    "#Vv39?QL)9%@5U|DaZ<c^E>{gcb!&^I@F4{o!3-Oo0Z4WStD<1uOF(mICJ$<OIz<^{u<?Hb50g(^iwQde#Q~wZ?M4+sBG^otoOYj"
    "jE%~3`TPh|=W-7}Lgjf=;YXt{2%g@V`M<=g!~5I(fT?QK|7g_Sd0&`rHZj%4UprUlUpsVYr6GQCo%{~2$KR-YOn=YuVJjnowW;gc"
    "j`C>L!stEVW~=S2Q8Y75Dr@h}dUR)cv>I#0-Kue%xjN6a57j{X7Z=_9ZPD}y*!z&W-)8mSnYZd#6>esht68qf`9*dmRx~@}B$LIn"
    "GBS1A_#?D`(SQA`{-E(J{)T$c-Z7Q$cLfnV8qLuUpUpoTwXa~_*%I7M4(|UI4*p^EU)p1TXJ_~wl`8!1ofUJx_?f?C6;oOWt~I=5"
    "#sPLd_M77Uo!d7vHZAY98p^Lx&mVZR4%^lrqFH4&zwJM6&!TB65Tp5u8)DSoqOv>sO#abe$oD2j^DzPYJ6htAF$#Aln$T=|g#&*!"
    "^XT<!m|nGDYc~Gd=&k$Gxc;G^O|<INqTQ##tU^ux>u0m|ZMLQ>_6zP_X6rke!`PfFzem_V%mFrY^s>SDv+An&Gu$b!8i>Z~{F{1-"
    "{%kTo8-G_xFF(qg3Y|8Xx#ny#yl65!Z~7dASz}{YXQ!X>5|x*ZUl_lgMT}o^i_+n0ch7O$uWbs(0=fDvvlWQwHr&e5(l+?OXgOC9"
    "m|F5Jbr7TB6adT5`U8u}x~_L(w4R^s`ByN4&tEZ%CHS+IK3mecv;J*V>>@>s*4xs9JL*N+16~mPI#i;$>!}WPi8|j+*GZu6d!jm9"
    "?k#Z#1K#Ws0+rmiX2o;f)X{aX$2(-Rhl;au&C&MZ*)_V!td)yq2Z?0XT)7{)VLwHz?pqg4G1|Yzyy;)nqdw>lI`?Jn^CC9&=6mzz"
    "jvg#bjos2n<*4Xlk-p@{H#G1}y^-+O%9~s9rz?8gdyl(B$W;e)%y0YSuhD0}d-lgXZ|fh=2cH$?pWE_5f<v_E=%9_$XImL`3IkuT"
    "KAZdLeiIo`>!qV})DcOYS7>K+PLcn7Mjt{jZ?6`U63fr_y*D%g$xlQHpA|%T+*uG$r=0nhti)nymfb@ab*Rx}p;HBT^SZ?n%%PR&"
    "Elo)botfb<-2PAEx20Q!$D2^+P3Ue-jyFOzAF{P^-_OE^<<IjCX7kiwZXwlb4ilSc1pF3OiuN3#)10j1r|@%_t3H|ul**D%{ZRwV"
    "rDVMa$I3QqmMu(h@MeQ&8)oa*P$rv}%9}t*7}~DI!A)eBw)YjNuN}deRxB@8cijuWx;y&pKNDtZGt2tFhKg4<1u68d!bZe%qMSeA"
    "`+WNYitD!i95?&i)`Q4@!6kPG>vw50i%YBpG+vn1WQX;<2nOo;m6>6-kZv$Ra^QVETgdZ0{+Z`~NxWmQjveJ0Y<KXP3D4X0>pjjL"
    "==uH6w&vG6|MToib2Q%3XYTtnUU9!~cidK;8v{unWAe$-8qefYAxJ_JD2*x3Y|mhp_h>;na7*JWUI(+ip0i48LbaM#X!H-<bo!cD"
    "9HVI?k}_qeLZ7`&vVG$TnJz~lnjTb|TcF6<YgW~Hx$pR4Z~h@wK8vODz?FYcZ@>9D8pjNKMynWoUV568fGJVClb5A^Wz04kN2nlN"
    ";Jn$^Q#G_&Ss=^Us>_DbdwacL&NB{FYq=zFu9mW6%_iSPJCH#<aDhV-SLpXYnHXEdXXD=Ho09nwS*UKAsYYH$DJ0Q`KiqE{Uo`J5"
    "9prs}+CbmTDs0AyE+4L{&nRZEgTS;b(T2cXaKu*i(D4z5!|NH3QIGn=GvdY5ydg1G8VrcM6J+Na5^(zbUjHmhgx)%^d?2k@mTvRx"
    "B*TY$1+iG42fIF-8Pdmf#d06}!9egLNP6m<Xtlz7)j*AebbML$is|Z(R(}bYcqdaDqZMyO(^($O{ystVD9q+GPfS^lV=|Z(Lm^ok"
    "NHBXw*ot~644h*l6$|^3Gyg(TTEY``$8MT<bWB$9j(yns{(AFgN{(3tEa{@tR~9O8Gns``$z-9yYBd_o13EOeBu3M8$gH45HJo@<"
    "P02`c<6OV_PT&7LRBK-56K-CnGcV&AdDCULbF`XQsD}h`%r-$MQOq`fO0e2Z%l$dIv$*3$-oGx82l|@yx>#ghbuaf~P5j4IhE;gj"
    "_k#1C`EjDxlf#la;Z+I=K)xPNH1cxZv4)C;yyBB(4+_pZiEw4yjR#BRit-0b8)Io9EOqUyYR98}{BFYY@z!9}o1^2sri&JHwC_zU"
    "H&Yxjy(rN>Pr|ONvrnuER_-7aGau`%9v>QEy(z^M&Sc)vZ1p;cQf6vr6}PW6*5AmLu~h8YXX-p*^2X9%&pP|-mL5jq7uuY$LSuj3"
    ">BHu{4C-1u&rvmBi|>i7X0;d7jn^Y%_I-`2{fg3}++u2*v0qf0%QRv-V=eSx#(<TATNN1&09BwM?m@iV8MBWoIKu4e@3)E3K%-Yl"
    "l6N*o+hx`wPU=@n{k0+B31oY@c>C9VKHpyxZBU(M)G6H!y6-qRE+pE{udkFFo7t*Jy1{%oW6NOWp*4Pyb-^}%Hl0mUkXnDBwGasV"
    "H~OnIhPjlI3Al;CZY;*snG~y08*qy?I+k-9ajlGY^W|Lv5Zs2=5-q@8qjR56XMU*`=-le#<)AY=!E%jv_WJc-lQG5E)IaJR^*x+Q"
    "A9V7w(T>2w-v#looo7nc8x215>zU{6=0%<r`oy%Q;~ze1UATYf*0u6Ys62l-biFb3&%cJAhx@#doW$&VUaub$D4I;nTg~!bo|$K@"
    "B{C5@E&sqY<j&HLyj*9VoWa49mFT42(O}e1NTzZCj<YHGjB=`KLWUw^j<NLOqZl1h&&1Neqm{XGJfC%(6Y4jZ885ugIZ*CK`{0tm"
    "+#9Mk&zODlU&(Cz6|Ca3zy}ab87Z()%&~PKp6p6y1B4@xp8#9#I~U=-5(p}>dJ*0S9yP=Jc?Bk_6JrNM@_gM&qmz=(81(DtC90L^"
    ")p$)s%!IKW%m7x7_9Jj5&M%5!SFFE;nGLB21{R!nRp!fOOv|0`W_yfim7WJP*&MQ2Jn76<M)5-&F0#b~&f<l<u>Pep^gQhGuil}&"
    "{#`_UKJmckdfVeuexmB4m*et(&CF*~tobvB(sP}^{xDx^Tag0aZFH)^iO9g1mtH7jlT(Ka(gOlU!sf3ld(3RO5x_YP;^T!NPBu8R"
    "s^124NzUC~?yg&@Tlv}P=uugp<23>)A|8k@hFjE7B-<qzSO1Z}c#eim7+WNG9gC{mIr8j(<K6PB8B5z|^R^=U0|KfOI}J-&39+jt"
    "GsnxOB$;QPFT$UtqS9~qodhS|W6DLW%iabP&Pq#fl;@hG<1&tQ9`SJLx^i@Y>)3E5gN*UK9`P!pKcj^{JDnDZg57bypg_4zJYY1Q"
    "DdO0x5os6A-Qotq1SlCpJ%NMg3CRm{Ubpgf;~5QK8P4T0(U=dLBZ>VzQm$JZNyjF@@r&Dqz_dtZx<L8Nrst`z&}VSgHWyVEf7q7m"
    "NBrSm_wj6JD?A!Q<NrQ*jF{ff9}X<6OF&4VCrseI-<T%Mi<=nN%7E!3Flq3E_E4;NtHZN|TgG44Dn)?CkVMLrM8sy7EoJD_Xfl(+"
    "N~%!4$<yc6t8>1ldD4uh6K6ac$-on3MIL1O2GU+f;*~vk`0RBt(FQmcXDUX@AHlyJ9;-~W91F~BVJD$LU}RwbN8@ejVq{}XkF){>"
    "W0jbb_To&P5zb!$^P<4GOfD25Ohj%RV|YT@mH)VCD4yhin83n@NSKIUoG*tIpB<r~5<wcHR@+D<x7;aEH@d?0zBR^ag~$`V$Nb}1"
    "t2x^C=hNvtP0J2>0O`~Dw#;eI$lBS-&P(Djc96NRB>rsS&({5h;7JBT`nfK`j$j1bJQsNWt?l{H(SXSKP!<pPIal37Ts3KJitUz5"
    "fS(`o1iFG1oy!YJ!A~d@mmg>ykIFExI4mr_(dx53ExLNfp4a?5y6)bveuMG&MOSZp)?aV;V(eT{Vn6#^d^F9|&QzI_<-EDA4zy1~"
    "=*%1^n|6FBHjo)6`0IiF=kjYkk3eerLdx}Mgjrz7*2cL3IHnlNKv>N{{c5z)%z+msKaMR>#gdb!@YGpE@f&xN8Wq_mK`tAE>;V^L"
    "#>sqL0n>?=<+u!dwrrr6#90Bdu%-;2%*N#bhQ(BxYh?4D07LOE9Ff-fjyqG?1Jkwh(@|OUen6{OcIMKVdWZYl#FOlI3%Z+Q5x;GY"
    "x<lTjWiptfbx%yV!rdy&8P$d8KE#-*&+7m`JI(yE9_k3P&mSj5LFBFD|9aq>XQ*rV6v>1k3WTAuWB9$r6m~9%yp-S=?t;UgS60Y3"
    ")%(wX-wMZH7!&aq_w$Q6g=iiw0+{Q}L})e=q0${KcHqL`HkV}CGcS4aVJZc1<R`{@k9Wg)cKVTvOt|gcIs_rr)Vm|!MKhfZ*)#xn"
    "vp}dZIIHB9H<MT8@ZwJiDO%(`noiWrEJi#nv6RvkrvywS%l$ZJf)KK1s%yNTz;@a|SuuC~3Xwdz{U+7KZABI&>c;k>D3>RZVLpUP"
    "7VJ4%Za!R?5i23{+|B$&BoQ1aTJ7J-b|Vy@LQ*6`8vVX_k=kKCi%<ND@wmrL%jYm(Pp98DM;nb!Y|nfT^$^|6h9Qw5Wou9{3wau-"
    "1cSe}PjU9ao`#`!JS_LD+Kgm1PiW18(&nX_%5XItnJOBaGM1+M8(s=zDf`Lg$`PP=oxhgnX!;(E9p+{RM~?2v=sCs;$8v2m#ew>+"
    "={TxMnCaboH|{^rE0^{ektc9grOiZ}j4$M&^By;rdVZDop3at&lWR%$**#Njn)OsgMYw-2q>XwFw4Ye_m7p_c$SPxSJh2@|e3Oi1"
    "%fb{h=lc6y2$w`o3@%nyUx4M9J!3BuxH=Iu;CJ<Oo@BEM8e$`EJ0`14ZVgP%iF}wBk(B&9(Kef-g{IsTg|ih-1BxHhH1NuBFwOB}"
    "EOgzAUNCxiC5X*_uW}HZj}!yHA{}-d_<jpB>9~J|=GXP|)k|uI`U7eDLK&d3B<fxg!c|bVv*3!OZT_o<oFIr#Uw+60*LvRc+A7ai"
    "w&55NH<u2X>?D0oGN!5`I-7gTVd{xo2y;7<$uPeQF+xWLAl($(&cwxLZ!ihd=HoBz+Nod`&n7;auy987x=w<1APy)B{Zy85IKE0B"
    "Fgob)mWJ;m91=?hgL`$XmN>-g2CFh`x}Mo2s#nDEHezS_^N7Y1YQ$oyVM}tklj15hx<3!Qjrk(jpC@V=U==Q|wM>dSA)vF+R#tzV"
    "LN8Sk*3iSH!IJ)7xmz368cYL~2(SbqmFuV!l%tV|o6BZ}B^g~FHhUvuOLay+9UMK@!D^<Sr0Q^!S2Y+_c*YePU!hsooxh?puMFo`"
    "D0@y|<>Mp(<mk+7i#+dG=5b4eLN<KdGVxN1V+FWE>wv*DZCJ%&aw(nM`^L{v$<twF4ojE7&$KYqtalKK?D)HUB-4|=>PH#azhFS0"
    "n6<;qwM1n4k{QF&TwdsXjhYTjXh-D@AbIQ|&XV=R-l^oZC>vO&gthV${Kx&QplwV=RYyO6i62+8l9t^;rJfIxRb+28+gMFJGVcWE"
    "rXcflbKnAX+Yv8iU^kY}c!5F#9+rW2ogRPg+Q6}O3A`I&%tITiu*Ez($TL-?(|hcmDG=QH<MfWfvQEj*PCHa&dV4CaBoS=}w$8!I"
    "cM!I$3l&@8d>8YiDLWL#lyo1fKrj(63#`iY*|Ljf5OKE(j@s>3!9gLoiFS#MGl1hLdgfajDFhS2Dv#dlszwLVQi>;Ddfp*eyEy&b"
    "P(O}G=MWylwwFjn13)_~$)H)FbXI`4=Z?q#JBG4O+6N%CgYh_AyMqdo0ua%{73ckCPwaK<-%tRVZfM83IfrEr+pl#Q>2c}0v+iCV"
    "%YdPP89S7mw|nB5+48Mj1ayLQwX4n-#Lzi?<Q4i+vf7<FgWpcfYV1IpG7i4xfua1tDfNiS)Q^KE-z7Y{y7hvaVLh6z@1!vf9QWeQ"
    "4XheK*l6&1E<$&ibtMIM;-MHm%UW!w1CXEDm2X|jc*Y}M3RXfYvfF)9*<^k;TS=zKy<#$x%W$;zsC@XDMn}{&LELn@LM(PPsuV5H"
    "R*sxrWS7Dmt)zWj=V<PhL@Ghp2JERIDpjr>5N1dC{A^*c^hA3n+$M(Rurwfm&>GguhrT_RTvqkWB9*2syYPJu8y5ywtjaGXU8H&0"
    "^~*=}XplZS^#U1e{|7-G;$Xx-bSvNQP@#Qhf5tXV9@{j{$lnofm}P;=1YM6PP(Czzf*T5-9>Ms(4y{?6ni_wofMV<$0)E1}b%99("
    "rv|s_LbPkAy@MCq#!NA%Tj{Z-%fZwgXxPsSC^teGAoqM!Ftw2h8)IJ3!8R+YWUc#<1RqjX#J)5*|06^eep?S7tV{kn#O>i(xrzG;"
    "6FEiPGcNhi3Xz?hZ~DQVA``3|a*N2JPupg+<j>5a=*{lSMBvTt$6!HLRMoM8(sp808LLDpk**5>>5p8?X3l|INhMwzdldW`?bdHg"
    "4ARqg;E5^6M!(|bZ?e)w6W_z}Ulh-JgD6rE{JGF)SEV-TqSJBa@3#ptkj(kd!x<oV@#VSZv;iStmZNBHGD(0*EBuI@MW^#In>1iB"
    "gOPIxrgw2}Fq(w}XibVXbxX*Y<7Lcu9i(73j4A9px#{eV;{Gh%$_Upl_J#Bor62o(Lr24cRe_;7t_Lq}IqjR15$DjgA8$nw0`_3e"
    "-XTZ~2z~%bs?}xvYq-rlKdfR*JeZn@lb;>rnLOfiQ)+(Dv1IW<Ke@R?&|wC7mX-M6h|ET#0RANmwLQ)$BXO~p8PH^T!8)CAV*ean"
    "d!8*DI*;VNL_=aC=r2+-s&-0j>e0Lxd1OU0Gk#8r>X_u797!xD^<`ht#Lr-knmPECxfD6@6;6|%q;lnnN@j0vOZGE}em_p=JmPn("
    "AxEbuGj@8RO61c`#K{E__ZyPCRy{eLAj228sgJuXU{vr8X40TlMZJ0Jf3E!M3}%t$MKcahn7|owkcfIl2<0JJJNoB!@I5`#VXQ>t"
    "p96I=VEPm)KcV7KHi!BuUP(MVZnm<kx&ukQUKSCZi>>DrU)>-Reo6cals7T|G8C5;Grj)duf1PCpe@9NQD4zIva@mb4@s7T58)cP"
    "Ml|2U7Bx1pgw%Y1zyR1l-{A@(-Gsl#4<#7sGa2&@hyQVy$0HKRzaES^0!^KA;^3;PzU_uTzxJDNsKxdrG)X@CjODB6TwB*<;oP%g"
    "WU!<T?AzTBIE=1@sk0Mczepf(vR>C9qi0}mX(#j)nCeVS4V)40%vAFR%Md9AH(zX~%D>FJNJ}^R5g2uLh9Is`&!Y5FxQP>}n%Gkx"
    ";*u|q`g3<(eh82-+>HMC&w6Z}Y@FFM6;wOQu;-KeuQ&NJY2Mj>0h?YU=s#BCkoMmB>z=z7ZuLI3qIXn-*c)+W#G(;H`<s?N{`dmV"
    "bA`jfnkh4vkvZ08=hrpIfNvq3%~q!H+X>FQ=7r_&;v@;3(GJQp*5-zTrjY$86(`#hV@SGnWQck(F{Y&<T-Ev6cE&svbN2zm#?7bG"
    "dj8c>g5!BJHIjNU@U&un!*x}lKZ&D<?RXIR5`;1tfS&%^+SeGn@caPA^Y__dW1XwWUYGA=+LeCEq%V!SK}>?HxVy(R<CGNrwStI@"
    "w?L;$qyPFRJc0AIhBN2?JW=>SXxC`;nTt{<&bzZ~4`N4+a~qP^9E315{Ods-0;bQ#Uyq3<XGUH<8pW^4ac`B<tI+mzk%>D$*S1t|"
    "e4F8{jOHgjb$4H(771QzD2`gSK$noJ7aWRCgRh9LJbhV)#N7;OV=N?b+s{;~sEoI=sAOlGHMeTGW)hHyGI^S=K9jj-Aa`mmcezLq"
    "`z90{RrGncGjt4!4Ul2<)4(Lb$hzLT((@40r?CI$pm?He_oIYRg8S+itB!^UW2y>Rue-+#=JKB(F9_HJOch1O$;O`*Atu4dC;9@A"
    "IPEa*u)OU`7(karZC9O7QefKimEA!CW@Pm$%(8KzCn73Ir6I*{sDAzq@s)KoM3HNErpTL-GV<|Y$=MS|zbb(cgGnb87@qr>sukf~"
    "ht>>>L`49>IoZcI1;n9&8c}?6S+7XkcG|Ekcc>=`+8lgvoF!B|Zh5h3XmZ;sAij7SUqAr~X^S1=myE#IIW3<w@*d=}%5NHb(2|fo"
    "ZzZohkwGL2+@+*%i))9lB5L+a73|=45de64@?OPA!~+7?L_L<{LJN0`y|CVq{YP=vL6Wc+(2+B2MR$^%V880(`D6=wNtG(a^rL5&"
    "J}Cm9a4-L+26=EV{wU!Ui1)>a3E#4lz#Z)X0a7lru!<(_yk0^?I~30Y22bji5tlo)0EjF0Y=!I3(gRSmwNLt!+4}ozM3F7>@%;Ve"
    "oCV0~Y{_`N5(nCZp74)dcQv3bqITM8Uzl7l!M-r}_rYwNfhLk-xe2Obj~dW6sDva*VZoh*?%k<ZB5hj&EvU-djx52lFT9g_@iUVK"
    "E=DAL1KTcdA9C?9-btMG3-&$c+n(<!s)tIXl+3g`XX@KglXW2CY}y!ZQSHgt^$Z;r$8A^4;5uFX-Jl7^n6+W&C_3pEv7u#SnY-%E"
    ">K^k=xH{%Rqk?K-UUlbAH~a{H2SNTe^!#uC;orViR*;yyM(_GnO2y3W^o@d^JCqPyj1!o~DwU+XtldtiAJ060HYUmalSa;7(Pbm9"
    "mk$!3y^z+^sj(D2<kv2r50Uz{NNA@d&qULBc=|t%MRDL}pes5;=&*8h;A09K@x@=aRWAw&rd2-x2$a`N38)%4C*;e+q>_XEY!m`i"
    "(sAAPr&p;dFVCBxyw}tuGg}+R#h1iQ>m22#5?#-)G+Q?E7IF*7=T%|TX<aPRPT(d<T{s;wBfY};2Mu~%<_6ODLymIC^1r&kCcUOs"
    "M2~cTDcrRTPpvIth0J}nV2rNhsSfv73)NE8onDiKI-aKOtvsVA+d~HElusI^<J2T1;gDMm>KuNG8Y8vWY|;<q!2EaP<Mvi~{zeM1"
    "Yt*S+x+LXD#2!<*)2!G*w7Fm+0?r+(CL;6&R?8EAj_9>w_Q^xo+c$K|H8p2KIwV%y$<3~xz1l<flYXGeAr_C=u;Kz2i~iR(-Sb#2"
    "Q#FuCm6st+w2z;Pvq_(Q)*^v#nDrScv4(Inn5u{7iDgxGiHAC3$a10dw4AOTd>lg)px@@|jJwz)&=dF-Mw(*Cbe(uJdJcy1uog(0"
    "jdX23JK53a5>%B8gNeuJq3$wQtSSj8?1hCpP1*URho$bWXjm)~K?NI^_Ta6tC`Mbcs_LBOZ>_^EnV%_}L`i(v#6v_o?K0zwp7FZs"
    "&QcS_eK%0f*8yYn89Mps2n%pLVt?uC%^l177-$IM|KBph`Xj`vsu5FcSftcJ&zvC(IOo&mAh?~*$%2zEg9T?i#)1j9-TJ9%Ju_->"
    "PN-cpG@q_=aapX70qGfPs&Q2b0L%x{r2lM)r2(PfdCrZ^-eG4B1=_U5FcPSZ175`*(d)Y0osUD(Vsv$DlFG3Wg?jiIZ8<GPVrWob"
    "2ar+n8uC;kPN(_J?nU{w9uNhV(WoNwm$8r4c3l1T5+p>)hxwjW<e}m2*hwl*l&^NWx2$Vk|7eB<rK^*oMOAJ4p^s=b0!|P5)zBa4"
    "&qM!XAy27TJslv?_)nRpj{4l&glp|qyqxEShDW1W5y65iRID909yHh)Qt7{rbLB@0U<bx7Iwrwn!bg}28Zo2l5qFv}chyKVQ>VI&"
    "pte8du#CLgW#sKAPr?v4lE>-WQMK7UPvb|+;^brj-uL8z1pzTH)4s?Zk5~_JGcQwzfVqJM!}@xsbz7;%gl3)Q5c%>(zKHyTBKPUI"
    ">xYyG>8V0KW))f0vk*lJF+*wO@=kiRn1tO!zHz#HUf2P{9u%ReB~yQw2W(J_l&Y<WhHdu?`x@qaOgx??lTNNcq*U`Yg6uG4BDlvl"
    "<gu*TZ}T%cYbvgABVX|10r8&%EvUdYBD{~ufm75{wbv&8h=={{z&3v^eGCX}dHsvHXB89A6ZNzx=(uzc;-9lWf}-`&<BppYZl0~D"
    "=nlylH_nU?IzYYBp`Q&fc((u&pfHkrDH7va5|6M*jT#!{@qWf<fTn4AIAn&e&lLd_vFykIPSmIwXj$7;F@kXUnG;5^D?1*|+@=Jx"
    "F+yADh7SThc?5yVeuszwx7+ppB8NO{blWXMIz8FEyUN?nEsjnGK}+|aQ*m__uJQd1j4t%^Tt6i9)cGdNx~_%?xxO*G>sy+T-8n5G"
    "PV%^Vbh=91LH7oElk7nm0?Hb&nxx^R-;2@x?zW(P)8qeon`Pv0Tg=aq>T^?bt2V^QOXxp5MKm7w%qz6OZ!~a&>S`(i;qC$)G@cm{"
    "XB@^MV5u%kVASp@N~WVzAni6FD9Z}R(3v^6W^&6Htpl>;U8Gz{ntE1%gt+ZOk>K_G9hqcC+EM`8ukBzIh$dP!6$tL;avC_7@UQ2f"
    "tSC%72itf_W=xfwFOu<VU%!Y<WUZq<6DL-sKsL#QF=;=C^&o@kqA2rhL<u(A5l`iBTxzTCGU*@ZKWXb+M#h59qgnyWPAKE>OoW??"
    "5>7dBi2OzKq_wW`q@q5608!eCy$gh1BcRH-a*(<H2DTNodyH+OtF_91m>`<@=X#suIY~|zrZ}ZKZ9bX|CwA7^@uK0*h|rBpkk|4>"
    "{G^7BJ4cFYX=Y6k#tE)K%udtcsE2}1?NB!#tSvvW1&VE>%BUhmA}M|tWU;S@-yRAvmY4P{Fz{Isy<q=^QI74<|2JaNg0NV(I$zj<"
    ")*)Lm;>$+%YPT{sVr&>wD2LQ{#2tXPH#A{SK^>^-!25#vqq>q4(KvXT9btm8Y-P73=!vqqS3)(G^{uroA|4x8z3y&>C!lP#Np>Jv"
    "Duvvq%kB_>-2np?mds{<qJ`}_?bV+M|8T+vmMtq3EUF6a|FNZGEEkVb)#h(WF`z_J6$(cqTFH9-ccl`I7e~rE@}z@tL9c(WW3__l"
    "6%f$cx>Yg?27TB=LLBeP!E8MH(~-epCL&;@*&%&>rd>N*r2G^M61baBWfZT~)*N%7+6wpBubscF9a1E1*Ir;6c4D78fzE^Dq;EA|"
    ")b_O9<*VWuag!0!A}QGVD6P9oI#J;9XgCkDU0Sk}NEvN<1AQcRb)PKS3kChrzZQIrn4H?s@+qf7KF{apgS@E|NAY8^);vH8(!O<<"
    "B_x$=6^r1k#G=gpvZk^_**{q_bGD9x3tHan6>SI}r|)*KW~2@Y0meb4#=nkV0rQ8!9*Xu5of8xA)T?cxywh)_vxIZ)m?%TR38<fi"
    "5vOimXvq-;w&sb!*s$PZi^4bYPxnJODp=KVYS2=g*V=ATG)i=e9Erk+VbDC`GQbKL^3C{}9xERlwozMkN7B&dwz02wT(Qq3o3pB@"
    "U9viGxq@{V4gLLLH%;wLyO1lEs&zu>vI1ZX%}Ylrxyp_NM?3*irSP|Ba6k-ZhPTmHX_~AqS^j|5(REXimnAI0hRrtoNDq!^6LQ!G"
    "!_D`Y5TG(X4BEktP(=}S*qxiX+eo@47iZ%Ly02-(ejHv$&)sgr<d6rn9o)cFrS#X&Dh-kY`gvN1c(lQ+%Zt4xFQJ{-0$(evG>!0q"
    "9}?!oA`OsX_+!nV<YA4Lw%k1do@;fW(Hk8WQU^c6VVXfjt(+*x>nGKZ>4d0BUQ~hXxE5xfXj3_K0*%Pex^E7S6&pU=2p*2Qyd|;Y"
    "+G-#H4W|{y8_Qst`M|7Ec;4Av+yIo;F780N=@GqjzfPov<z{Vron<{+UCw0WoR!idtMD-4Bpng0Dk{G9cgG**(PZHDVa9C}9<Ghf"
    "box!-(OUb&u0QbkSXFc4WaQ(bYJMl)e%@g=iB<*MY~<Z8iZjBZ6Zok`5E<RW{42O;cOy`?5yY=%Q*Y~H9hF1B9F%CP63L9?WUesr"
    "%d%c2@{xE1&6T~EUdOt&i;TSuP=+a6H_7VZ$aVzlIK6@zs_=ntBR~nL%lOrgIycolTe?{`yUn_Ztk)%O38lCImYPk>xOWwGtIpuX"
    "k$wNgk+EZ&r1N2J$5(Ms;Y<vY6RWQlC|HTyu%LLK08?a@_}XfuRbqQ%GuM$JBJ_f-T+ZKS?4}Y{I<SydQ!t&eLf=GBsiGlwRq{#`"
    ")AH)E1G~aZD+Oj61ZLr5wezVjN_==39TKxoTJK$p&*5YEvt=cxCR-{>Rgj35m*1vAM3jrJ>h5T&Ejx9<+&SNKSoU66G92F#8#p@;"
    "cPKh=%4!|Ns!vnO2)0}QD>`YA(P11hf?hpf1fbQ`yC_9vI;Po@JBFHR5ilejLp{TQjuQDh-6N-kQ^x#JD4iV=yqqE8x+W_G=>e);"
    ">tNVgVUXqu&u1S~Ez*%?S4n!<mmAiz4y%K(3Er|q>drK*)}y{XQq$EaHbtRU#Y2>^u2edr>PB@g*coNqnY%oOqk(LBYW9ojSSFj0"
    "Dn{%VdJ6c_%#rr~=n-ieq)5jT3|JzRb_YX%yG&EF%*m2)-=+k|RuW|d5f(qmsz67~=@I!8f}f%!Oc={%<|ot+(8g?fr~w7?o)Shl"
    "h-U6F^}RCd@Y$4fu=~mrM&0i%a{H~AsRiil(j}U5%?h~X;Ssw@_n_9DJU%AL&hf_vuSm*h9GiMo@Aej8U6hR|I!lUSP+7Dnqi#6@"
    "(W){VV(!hFAP>&UQJ$7?Le{8^@hJf09oJI;cpF8;86|~fLcjo`>>yLMeU>C~p_F7ED;HKB>E!+>Gk>1i5!sRGfUn4UOo*!h$ZsG$"
    "t8fBnLZfcTBgX8)MbVdIN?;v(2F)Y=I-O44KxaRk4^ern(~PlVQVmSTh7{p`2XzUMo*3H&7I4&sAc6ts)t_GM)@e2FmebNNDozd^"
    "r)<GJnAI|}nd|h1aH9fW?|IcwJ2d`9{j(Z&xIhp8fX}A7*%}Vm81Tn0U5?FFM!7*kj<cUyv(5>Y9rR|aN^zXQZY(y-Ww8`xdXO+G"
    "3&`EV4uDku_t-vpY){LNtgRdou_hvrcc?p-f)~}#71FM^Tq-R9asBvAtSMq)bIy?GIAh{=f9-Bqxd4LJwPQsonLBtyXRgvoO-oso"
    "IkX7B6dX29HBM{PB5lry%8k=@KCl&_P2Hp0wX8r?Lh!Smg`aK<XVs&NZ1pisU3WQ=CqnJc(9+8lurPIQyepX|3krq~+H}UDc;vrW"
    ")M`jryK6wh0CNOOC}r$o$=q~_hu1m10-<lmex;*RSAe0uG`Y^%J4dOE?sjVd>~Gc&mEJ5>G+X#%H_sxKtE{_4G|PCDLhqoT+%ym+"
    "$--iKB-v12IA~+XE;OLpgGfX^-X1g7GxB(PP7Vr^MIYj$@!=G2%RM4#=~gM@TMPvq>$CwxD$jn!m|Y#?E#69Px@g#EXrXv+--CP_"
    "j)}^@(vXuN2p5kp!c{zSXeiMRyE*htx9^f42TyQ38rH5|g4IvnbLZ>OXr3?10w>|@YJ^06(;fEXm}$I-2QTUFY$I&LHkZc&i@u|Z"
    "#+0;5?F7V?4n%2(Dz%~|w&$It5HHB-7c|V$I5ziaTytX!npz1u@ERzyWtGbao%H!t4MmZCT9vHN=s;0Ur@??8T7Nbb6c8&FQJpfT"
    "it<wJTAk^rK(9`t83WSVF}=F_gG*}Qmc#YFmlnVxb|-(tjM-Q?#SmGFBCN&Z{8;jm+!(OT?4(5FsS`VVxS``I?qjvk8BSI78OYlG"
    "O*eW5x)Wu0sj$;2n04@)z*dB_46UV3RN<g~`0VW+6%pBra1*IB@0QsjV%|Go8Ov0(Q6{Syyr{qSVF%&L0QapXP52TvnPFmxQe20U"
    "!irX(**-U6*T=qF7@>SnICC3}I5KK1NSg7+3X;%C^kF1eS352l(`2agKK!TY^cU^YD;ScW+Iu+`?qtjqjkdNT<^F5$U1Lv5;AbOi"
    "?@(KtsWY(eHYNDdk;8772;I>wv9*H74!G67NGJ%SC=vg%tt3jOJqPD*U)dbl7R5m+*y)<qJT(s44qnUxcly{9-BP9fXj7M|D6LlD"
    "YgfH3n2Fnsni8sm)J?_Z+Xe~t;n^VwfpGfcv`al=-C@_C@-W**w<4M|V{Vb>s&5WQrkD)xVYHJG)te9tij85wK*9}VohX{2_4Kq)"
    "dZ15j^?HSEaaRmWlkwWh<eXb29rCDw5eySIcRL{=yK=j&lah|*;rNHq`%ARGJAJ-VGZ3@kK5{~2M-|<e_Go!QS4R0v7}<Vp{z%kj"
    "AFLo(_3m`$LADu@bj5{^5HXxCRJ*V$!4hWCGvY`Lphg`&hzabv_5Tc+@9g3EY)hOhwn^&`JJ!HsQgjl;gfA~TD46-R`&?6Np}ufL"
    "hWn3L(6MdkY@}XszPaW5FW6ME;U?2p9yCX-3RK+LlX{y4%h208KPloGsz`*(E<Yo)3QqZo%BbKW6?-82-7>W!5gES%%cq8-+m$6G"
    "VYj4;4Y)?@w61$0CU9aT4;>7k2*N9uya2bc>N3{4j1a9-L=oVi?$d8sQ2x`gJ3Hh;W%ua9t)dcdFYC8w)Z?qlc?sTr^?00VWjEc<"
    "q#~i^X*Ls2Sg=#QYC#eFKAlZO(Aj~j>@|WO2ig|cc~V&WxLhwCDvU1C2}piiRB8PYS0JdQsGxKA4rfmWzJ|7A6psfrh_u<S-QJoU"
    "Zgq*A<V2?Qc0#YB5!ju!R~-X}J?#s2y3UkxT7i+o3JsLQU0g88T4i5yPHrbe2Vtf<3>*{mP&-BfY&x);^-+d3qpK(F)&Zi!_fq=F"
    "i<P@FC1h+IP!f1+?=fTRObR;U!b*`3HByQa>y9CuYRW*rBP=l!4h`t)WNc~t-nAf}vgi@J5;nzo`|foRKsv7-G@!nFrOE?R<2`VR"
    "=v+cU!(QG|d6Rc@St+6f*!Qsj7;ABd^c0K|oI>r5F<dxVI&qpxTq}lZTyU=XbB?*7#?PY^RRyPNF;aNu>SB-yt0yor_q+Ku2r1i~"
    "m^Cq!?SD#xnuinG75vuKz$)P?spM_mp#35HYK?81Z%nE*B{_AZ99txITtvscN7WRvQ6*~HLb>eo5g}!N@^AiAc46ntGP+XJ&a*aD"
    "pHLjB9s-Q>w9)xFf<)vSV|GLgy3$T0;2}aCn@bKxc5Cwg5C=-hs?@AXYuoB4Cp#*|<vf%JQn=MqNU301M?Qg~7q<$R3pR!k$8<{9"
    "F6D{_bO$0Y+;4O@O6hziKp=P0X+<qh0vi3<SIax<av$9J=&#-GG$oy@6lI^kME~B*$KS>TZAV&%^1JQRY@{_UZY?AB6~xQ5>@I_I"
    "7@Oe^opxQe)cl%eQqR*9X^a#7#*Sc<mQhEF^BG#l?xS;yr3_Z2jaf74F?&M%iZ(+gD0u2*T&JE(abl@^Vq0xHyLlgP&&nC_K#f3O"
    "U}i~s%F&)LTsWtmhP3FiqSywQQ8C3gxHfU)Aq4QlcqW7JM4Vuzpvwn?kBxAmauQ;thEs+TyKP%KM1stDaHN9HFQcFkp%VCfuHbI("
    "`#z}!S$eyPt9w#ZrpB;+wS^L)%bZ6YLw%Zq$Zb5HW0A2#@-|pP#%zA@lHx!21sk7)yt3IMNmO?=Tr#>kdv2)Sb*66gLg;Atrb@T%"
    "0dEwePk)2g<u207-qymC4Fju(5cxO_B4VU3EBvA8x;Av&CD^O4hs(omH<b3I`(@zu>!uN+#e=3sMaxh*DhFtBDo>Cbbnn@^T0!<P"
    "41K&{^Oop^u28U7-jQ1|^L^Ui3I!pfee$%mrQVuD<P~-t!@qru3m%_`QJJ_76_d!ZrRMv%TY=E>M4*H@xj~W2aY!Xqb(1{yK3v73"
    "x#(WQq@84vG3xGpC-9~MRv~6sV`2w&yRJceE+BlL?=aakol?38SYpSKzrB0^-1efGp%<sM`jtHFp7cws8}ZwnQwgwhAuVTb-r4YW"
    "C7lvfV2bt2r%#ojAZ48=Obq~KsmtEhnnSN`h61WzH;ICUeuE)n{&$}en7uxtPIkA^wF<p&&!r$oQAza0t6GTMV3nNes|=a@mbVWG"
    "iAz^44ah5zD+n-WL1z>a99YXv+Xm|XQ`AsK!^Wl+qEO`5)<{KUwndNZRpAeb9z$h9qxw)#0$DxWmi}bQ#Q<7Y!6tGD4q8Lgl5b_!"
    "#AOwn_0^Y08FmWYoW7CLR2g1bt>kjm4W!AyWgI7r4)<BsLeXVZJ65ldXP&u^s?RQO+MhTtS8*&A*cayCu7U(81lax{4v>5VkXqeo"
    "saM@*JF;cDKUu;{fm+k$at}!m2XswDT0w#Are}p1#I&!{?a|Td0=R5`orA#=`oy>Bo^&r0s`y3k&^8RP<HhKnkH_DPYD6@#?L-T?"
    "1{*4Qr6}{(=2BLjOhk*9*G&{D_p)0{VP#H5@oZ-w=^IN>-&nAOVk`Lx+c{U%;d0k->XqkW&@HdZxl7cM6(y5)97uY$VKJ*fzosn)"
    "BF`iHRcvX1f0*_kHl5@mIa6494jqjJNae%@S`p794CFpXAKrNy37=VmGdH0MvHqk5cEn^J*SQ?aY@qftm>n8HNb&&m+u#f4LJuzc"
    "YbYXa<9C@)<4O|Y!Mxlp1dx~Nc6wA&_E6GnSy|jqeTh?z7a%lS>7_^kibK)Yhg~yEp*JFvFWcu5Df){TdW^i6;faj_#{7{GimK+#"
    "m<Fj8^(E{Ky%+c_c0zbcTAZN;o)!#X=~HR?Q%-3=#P(8CNv0f>mwx1EohmP^_@ee96e%j~<^~k_B=RC{BwAOe4^|<W%CKxZ;6(?q"
    "usd*E^Fo&LMjcjSEPGnFCa{PN_b;AaHoH`!Nj&WOWK}5?3(02z@TBdQqXN~E?z+@>_W<-c6>QghDvFF|5oD~vlgWzTM~bLZi=;kE"
    "-Se+qB_cG9nz;&NeQA!e3@Oj08j+I|K+FWO*IjWrgzHctd_78}Iqo_|2U{xJ`vOLKx8y9`!><2Wlc-{$=>7&-K(X`EIMqaF<kM&h"
    "PZka*U&jg|d0)L(rlHXSjk857^_^(<LaS%pkr#%!m0EP})*)oZLc>s7jFLj;ad~W*$Hyw|U!D;ox-yLx)Tnl|(u5?llHk2zmTDd8"
    "P^b#87oJ4boUAJ$UZxed?SM|Us3<cfSOG_ZG};CieJ*uG|9Vj`Z8!0yqQ00_uPfqEGsZxc_I#a4jhq`pi)IRNY>dpcHLpBfG8kC~"
    "K-mjrDBQ{2hC8x<PsTN!yLxd2UoX{c{IMk{%frL*vu<{iwj&CS6$Ej^%^~_}y&Y|MjhKx-M{#iR(9Y`kK2jmqWrm8}YkOy@szB~v"
    "HdvGx;Z?{qTeYKBQdXzDL|B!v`P>xf4Q@;o8D}nGsX{J90yAuS*S?U61V*(v_6A|nVJmnJX>rik<VYnE`<krA0vum;o$_*;nqWo7"
    "p>j^Q94sV^Q`oBeRct$eT%}v*%IaR_MuulL0qw+DFG}HI@lpCR>K4Ne#j$8xN2popIxK@REGYX2mGbR=dSa*qm?$zGkoEDdoOs4K"
    "a3A#n*{!l`)SYUDg7Mf;%qtf3F3mWjd#RzJ{`7sh8eMG~>fG+m715mTsJMD@oFdn2G%DK+$?ACkfxebl@X1z)=8YHZI%Vj?k1Fb3"
    "+vsFR2UKh>(s5gho+!CCg-%Net{B}abhlwkbWk5DF-1|e;|7!xaMS%Ml2KzwW2gQ#s>9uL(5JW-Jw#m!s>*0(T=J(wRIn?}NSo2M"
    "-31lqV|>cE$0@T$QGM`=2k*yWo0@>;kDd2qd0wnaC**cF==jY^**;R#(&46-L7nr+xdGh_o@~1@03zPRFB!%A(niGmY$)YzSCD8?"
    "%Wdf*AG+eOf2#wUD_Y3~P}@)VZ8Te=mk?C9MwUC1>Q8v~MzPl8vP#Q{Hf+o)lqJO-`BZ7&FO6Lh(NV_}6QP)1pPmr)pNl+^);KdE"
    "pZkN|E)P^w<+|##R)g-dmY~DZX|6{`rX6J^Y>=5zc4<I&wx@(T<Wkx0$&(37@+6KKg53S51Xyvk7>alXpHQM@Hw1}0yB?LOhBJ@)"
    "jMz|JfCm(zdEK9@s{^>f58u>@a@S6k_4eRYQ)lrji-Vx>G$Sn9150$!s7Bdu2@B{;L8Pl7&B(nWlEP5&@l@yt269&Y#1NYUxVqJY"
    "yuh?4t$7fGcG`c`u#j#WRp4HtIx{SLSeWMsyw+8Eh+DP?wFPp<qUz4u+sslhq)FZ|#gbrT(T0ba21=aonm&0<UQ>NFD;5p@v3@)?"
    "fb!M&(&zb*zjAzOHqO1Fo@RSnp(bHj9aqV4<{+>+L73MKGjR@$%M<aby79;ExZE{Yq^>p@A5g2X#K2>O;!kp_NePLyW!GF7ot3GH"
    "LWcI(Y16N&O>j}Q!;89I78mbPv*o%TMffB)r3}3iPcKogk6X2Yi|J~`#+VM88=W6SI|+7tJ|2mtSX<Wp{fOtrq{7kYj-~g1{xA2k"
    ">j3"
)
CELLS = json.loads(zlib.decompress(base64.b85decode(GRID_B85)))

def ease(t):
    return 1 - (1 - t) ** 3

def phase_at(t):
    """Return (forming_progress, roll, top_text) for time t seconds."""
    if t < 3.0:
        return t / 3.0, 0.0, TOP_OLD
    if t < 3.9:
        return 1.0, 0.0, TOP_OLD
    if t < 7.0:
        roll = ease((t - 3.9) / 3.1)
        return 1.0, roll, (TOP_OLD if t < 6.1 else TOP_NEW)
    return 1.0, 1.0, TOP_NEW

class Knight:
    def __init__(self, root):
        self.root = root
        root.title("lone_knight_2027.py")
        root.configure(bg="black")
        sh = root.winfo_screenheight()
        self.H = int(sh * 0.9)
        self.W = int(self.H * 720 / 900)
        root.geometry(f"{self.W}x{self.H}+{(root.winfo_screenwidth()-self.W)//2}+{(sh-self.H)//2}")
        self.cv = tk.Canvas(root, bg="#04060a", highlightthickness=0)
        self.cv.pack(fill="both", expand=True)
        self.full = False
        root.bind("<KeyPress-f>", self.toggle_full)
        root.bind("<KeyPress-F>", self.toggle_full)
        root.bind("<KeyPress-r>", lambda e: self.start())
        root.bind("<KeyPress-R>", lambda e: self.start())
        root.bind("<Escape>", lambda e: root.destroy())
        root.bind("<Configure>", lambda e: self.layout())
        self.items = []
        self.start_time = None
        self.layout()
        root.after(3000, self.start)   # auto-start after 3s, black screen first
        self.tick()

    def toggle_full(self, e=None):
        self.full = not self.full
        self.root.attributes("-fullscreen", self.full)

    def layout(self):
        w = self.cv.winfo_width() or self.W
        h = self.cv.winfo_height() or self.H
        self.w, self.h = w, h
        self.cw, self.chh = w / COLS, h / ROWS
        fs = max(6, int(self.chh * 0.95))
        self.font = ("Consolas", fs, "bold")
        rng = random.Random(2027)
        self.parts = []
        for idx, (ch, r, g, b) in enumerate(CELLS):
            i, j = idx % COLS, idx // COLS
            tx, ty = (i + 0.5) * self.cw, (j + 0.5) * self.chh
            ang = rng.uniform(0, math.tau); dist = rng.uniform(w * 0.7, w * 1.3)
            self.parts.append((tx + math.cos(ang) * dist, ty + math.sin(ang) * dist * 0.8,
                               tx, ty, rng.uniform(0, 0.45) + (j / ROWS) * 0.25,
                               ch, f"#{r:02x}{g:02x}{b:02x}"))
        self.build_items()

    def build_items(self):
        self.cv.delete("all")
        self.items = [self.cv.create_text(-50, -50, text=p[5], fill=p[6],
                                          font=self.font) for p in self.parts]
        s = self.w / 720
        self.t_top = self.cv.create_text(38*s, 96*s, anchor="nw", text="",
                                         fill="white", font=("Arial", int(30*s), "bold"))
        self.t_202 = self.cv.create_text(38*s, 136*s, anchor="nw", text="202",
                                         fill="white", font=("Arial", int(96*s), "bold"))
        self.t_6 = self.cv.create_text(0, 0, anchor="nw", text="6",
                                       fill="white", font=("Arial", int(96*s), "bold"))
        self.t_7 = self.cv.create_text(0, 0, anchor="nw", text="7",
                                       fill="white", font=("Arial", int(96*s), "bold"))
        self.t_begin = self.cv.create_text(38*s, 260*s, anchor="nw", text=BEGIN_LINE,
                                           fill="white", font=("Arial", int(27*s), "bold"))
        self.digit_x = 38*s + self.cv.bbox(self.t_202)[2] - 38*s
        self.digit_h = 118 * s

    def start(self):
        self.start_time = time.time()

    def tick(self):
        if self.start_time is not None:
            t = time.time() - self.start_time
            p, roll, top = phase_at(t)
            for item, (sx, sy, tx, ty, delay, ch, col) in zip(self.items, self.parts):
                lt = (p - delay) / 0.55
                if lt <= 0:
                    self.cv.coords(item, -50, -50); continue
                e = ease(min(1.0, lt))
                self.cv.coords(item, sx + (tx - sx) * e, sy + (ty - sy) * e)
            s = self.w / 720
            self.cv.itemconfigure(self.t_top, text=top if p > 0.55 else "")
            show = "normal" if p > 0.55 else "hidden"
            for it in (self.t_202, self.t_6, self.t_7, self.t_begin):
                self.cv.itemconfigure(it, state=show)
            off = -roll * self.digit_h
            self.cv.coords(self.t_6, self.digit_x, 136*s + off)
            self.cv.coords(self.t_7, self.digit_x, 136*s + off + self.digit_h)
        self.root.after(33, self.tick)

if __name__ == "__main__":
    if "--selftest" in sys.argv:
        assert len(CELLS) == COLS * ROWS, len(CELLS)
        assert phase_at(0)[0] == 0 and phase_at(3.5)[1] == 0
        assert phase_at(8)[1] == 1.0 and phase_at(8)[2] == TOP_NEW
        print("selftest ok:", len(CELLS), "ascii particles")
    else:
        root = tk.Tk()
        Knight(root)
        root.mainloop()
