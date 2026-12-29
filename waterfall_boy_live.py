# waterfall_boy_live.py
# Run: python waterfall_boy_live.py
# No install needed (tkinter only). Keep the name ending in .py
# F = fullscreen, R = replay, ESC = close. Starts by itself after 3 seconds.
import tkinter as tk, math, random, base64, zlib, time

COLS, ROWS = 56, 70
CHARS = " .:-=+*#%@"
DATA = """c-keqcX(UZwe5>F*IFB3?-lHwAPJHHh+YW-1PS)ui`c{>QlbjgC{dz%@4fe8NmlROs<vF@IF9W&b{xk!$w_%9=j7#`n|q$`r0yU4
1K8j-_ndQ#-`M&r&Q2v<B_mPlbds!1BcT=<@ioYZhc=x^bvY#1q$QqaH3={(NQ6yA!t4eT<}^W4g$6?H3Zk7mlNPL8#Vm^_m|@`r
Qw-0hvgv&^zOxmio%JB?s0C?r1w^%!LrkX|B3jGv`;`#YRR<9rO%Tyi4+$OhV4mxwr!GXZhu?beyWa_X{q<P3^@g0y+MPzv+$iGb
F3b^@y&ugQ4+qftopH3|q(8N<i>2zN>0sNCK$H6v5LB*(tl=zht%;}l*{Klh${}7hHSw%31TRxA@lhm`5MwIwP|ApBZU%`hkdYW?
7V$FX5{Xtx!YvvSVAGL^Vm(Ba8X?GOCRx*_(Xv&mnQh5(rX5>KO-olX)vPg^+TTZ`+8ZIdy#XSdYaphz8e-dOA-u5~!tjb{uYtsY
4w^jNPTTev=*5pB`P*+o_{$$W_|`|hY~3AScI>4GTd>v5x@NZ02bUZ8%+pb<>$E4W*bznzlkp(!)k0j48e;mC5H(E;VO1tj&B}wU
K0KdW198{`DW2K0)&Y`yHDTFlM3ASEpqvyU#ePcd@kCag00jfd;Az$nKZBNd8S+S=MN2Z=3J7x*fNSX_t6smBIajY^hDGB{J%5}k
`zvU2ofTrIbwhMVE5x+5V*eT-dK%W-)dV3emEc~drZqcsbo_EAyYNvgzy4VUKlVWsFPTiI6UQ>y{ttZFk@MADUsDG6cINU;=fYXz
34c0r)tfdP45Qg|vq3wN0$nHlXxa8iTDCihX3kYWXbsj}l@C&f1(K?*;F~8WT%AEYY)ax$Y9d}G2As`IBDUla!Inp8ZYIuXI;pPB
gQi9W_?na?CO?m8YYiaB?`enXXyrsHEnCq*Et6}RVSEAAbY?-cGlS#~&!SmFvuHwRA5H1&p{YaDXmn2-&SgE+@6yoYZ>9YHZ^QT}
zYO4yf9uEBU+`gzHdL~`dwTexL(_Th_&Dnxu+nd@XY$@7QmS2=2!)%Hsd05Sjp{dmb5jy+JQPAZP6g7IW05pzNC{zWS^&3(B)Bxt
-=L$3svN9EMZ9VX!J{%CJlt9$HfIs0N+tsCAys7%AtQz4x~!ld8lk~1CwQxKNzsBFS~Qdjc|A5TE*PS^kt%9jI6!UltEj$92I-AP
ko65w<?J~$cWjhqjE+*-&`f-7rP@U<y7W>yd;EJTzxT^9e*S(8-+CjQ9ldMjukJ4uHgD|WUp$#7Y}(MnAMca%8;9h4_0c5Oejtga
&(cEhw0sEfG(pa21|)RJA-Ovh<fAf(?p8xkry0!kR_JI~(edL6%m-)9(`6wZWj5kr$J(@6#M@~i{!Ryk6zhnOJ%t3C3?$fA4AQ#U
kkT=YwyaO3od?pXb5cz+I`hH2WQgW3?xW6$9;)clg1j*g5~`h$+1o>n%a^g@wKJGy#eAk6pGkYql(CavWbu1nCGg8{6L|m8EH=Ee
l5O1H$A9<91@V<Li-lj_=@tI+*eP7R9LMKvh@j=;nY3|Z4Am`4fz%NdB+bx3NP`9Z-Fo6*m`6fN6eOWr2|hJu@Ts#yxYGtT%d+Xp
kAs*P_fKqA5s6Mg1YI`qFl$LzRU<^!cSCpy?n;>(A{(3#R#pxYV;0Hj$%D@0G8)~bhE&|`=(b!4t+GHW>Z5JxOx(S4+&v4#*Ek`q
vz1!L=dt`16U?-_pKg3%;g`Qx@^im3@B<&`@yUBKR(C*455G5)fAir<@h?BzAfDLeV7m_%u#c`~^E2-Sv!(?xw0N-;?2F@}Xnii7
c3euWtJ7&vqaFeZ)x-~VF|u9<VKsRmvFJ%;s|f-sETHT*Lf`QO%9V2Bsmdl2We#C^S%j!E@o)4bx!eWOr8N*&(gM*~*VOy4q7sO4
>mjJf4r#6F5L%l>f@|#%(a;JR^(|l=ZJ~x<1t{9GA-To~>gipyVdHw%ynhAT__~mv`o_W!e_`Oqf04^iJdWazZ}{^w*RuGh&ku|L
`sGo{rYkB|xF!HZ7CBk5%f>#qqvut9Nsw8W0g0^!NbPihZlRLK4@~t>4?gA`;$x5#-!dcdw3<kes}7{~HQ?(ifs*BN+IJ$7iWPF=
rNn*9$s&IEJ`nXJLXktl(er|9ia=Uqg=lLok)dCtxvRm;SU{rHDxz@MA;4)RAx=AF_MsotRfBD&j>gxhA)(O>k(DKo-P2BOV`H@A
*h04A12^CNVKKk>nT4Oalgp1hkn!y|RIF}eCEImjE}waLh?Q(fprz|$Xhekqd`c2Y{`^FkwkeEGo6^UXNz^ef4$}H`5Q=>hP#-di
4WO<ngkYl<y}20T>+7L$X&UWb9ZiSUM9|Jn;nb@D{m-E!Voer_$j&6vylfJU^@Ugsgcs-t7;*`7X^2mOip1l6NHm%u!d;8~8>JCN
^;mBX(adO~Y2B?<Gn5BK3ly|)+(t{+*lES8E;f2;Dc}C4f{#CG<&9?>*zy}?{QPGMzW$kkkKHpf)#h?)T#`-u4;om*mQ>oZEsUmh
MM3$DGTJ`3fm#;?gJp3HNLzEDWN9o_wWff-B9rtDl+X(Yhj?LU6Af3Wh`*^CWbG!HxzCpl?)IjO4tUba1wr6xR}u-H(Ff<)1A7=C
&ml>QJd&u@kg&WQ;;GId9>#1U;2sB{minWg1Y!RZT4&Sv)&(@GtP=cfxx~+^BjF|W5MNgbvkyhmIS14%y-E++LsnSuq=vWO8sRP1
M)>Z}to+(<jKch@MJ#_y1#LM!#Kz9G^NIc5v|xS|=ttururPs~K0A#M%<5sj`KctXCJjPr6yRT|BT23_66LbMg@c29&g2Z1)P(GS
URF9+K^s@b(dl~vsCpm*Y{ODWsg5OH4i)jhvwK%6P(PK#7k4p8t{{ObEs4|WNVH0YHD;1XjhuulGKeTEfq3RANNjmKB=;<#F_p~_
TV;i);!=pPBZpO1fvP(K%F*L<sv97@s1BM}SZV&E0@`|HHaq;`R^im`Rl>=Olfr@><NU@a_r-f2Ef(50WYf$RWRQYfl2lv<hj$J0
)O-_!=gUcqD-mnVgYZH<#Mzw?T{{4|ojo+Rp&R$70wRrOQa&dEmLHYS#Ya7<X+R43y<s5BPaqOQCXqN$U!15jSf|*TN4&HO5>kYI
;A+IrcY|1o9-k*8fjFyT>>tZQjw`Hyl<sjFUt0+=)kcV^>4KQDMhJ11g0CWxxVy?|WPSle7ga&9$xM<fDj;s=D4l)#rSRQPzm@#(
$6rcrzI`oz`1ZMY;rUcnzbTZe>djEuSwZ97RZ!hgNh2+G2sTXdt_vc{k!9_6NUWI#aV;Y>y1o~r?s{aDDyUePL8otuq)T`CQBzMW
B;YJ2AX_FoV~K}OMg$|)h??bL&qf`>_x23pRh)+!V<l4b2%dxdiCpSksU$vb6%n+lBmn&}wy^^uiwkg`N|A}$A=*^|p?DU5Wbp*N
KM_VFiLF7-b`*fWCYNMxJI_*%-{n15uM5BU@e9e(H?PG%{y#r?OdgoSYey_}$F_RrZm*_Eb{7nfb+XKo5{Sdkj;(2jnBoeEDJqBf
+Ac_J?8mDMq-70|R@VTUX-2RkYshM{Ah#$7GTds&ZqR|QEDL<Ge_m6y6{4>fVqM5pKCaAn{R}Kn5P#hiuPN~R$lNX&@p5Gm4?`;P
!Qb_^XAueRXHcOFVk=tT)feV)LLhQ#YE38hA2UO7B}ml@lGr(es*gS8@%!$vWgom0{`tTD=yCg-uOvVJ{J%Z!e|$h(IL$<F9<Jrp
y|uJsMg#V~2<m&AXi9k%#8tOJ0`@H)>xye0faInD^w>^_#rm?Us<93yq}X#HyEFq*-8m3eoI~=eRM602q*L=L<fagbDFb_$Mm!2K
iLVRm&6knTQe<$e1w7R<;_XJQDZtvS$g9|MPc8n9CYeA^4DqpQNF?rAH0r7peKOot22l>Y_r*03Z?i$N#R#$8bEx{%OP;>vBAa#U
JpbKaf9LV9fBoR`r@wtJnZK`?RdhLN@AN9Vcl#Khvvej)DXD_#!*w(odl~M;y{>4(d6|J%Kg5?efvm0(QY&k~ivHxX8liq}8f{n+
P172ZA+iejw@d}$O<CZ9-X^hYh+tB^<7u9cUptVu?dc@Kp&&t+0mbN}UYMmkuwR}o1(9H1CHg7W!M&a0Ih~qB6jniOX(Pl}cS2A>
K6vNKNh;PRvl&3D(U8<7dsyCq2VA-39J6jc%}#&#M*Q>7|K_pk%qgL?*GQG_V(1vDq$3lhtbV+N%IgXty~qa9W+U=_AxUW&pb2%|
kW|<8ZZ?zZ+CYu0Su?7p_8ECF=Ta1#doh5`IvhlE>oZa33b8&bc;#XLteB0eY((tPVgGc*%Z+>JmZSD$ygR=~rHM%LRquFvN{im*
4NErhMXrl1YX?tVF7daRNuaq9_q726Ey%C=PLg0WL6lNS5*>x0UVD^jPrcxo>rSzXy%+iGZ$Fj%?|*&aF>}*;?m#xFnXjQe2Scc9
nG|<S2|e?xsS0zkx~2ru%gP|JtQvdLh_l%ZDQ$f;ynH&8t~b&74<p&`FG6|wu2`xWPlEEbNi=6L2Xg9ckXea5s>0nu?~+tlF~_6N
p+-hxo(;yna-2&+k^W9sCFmUj=6ta-od~idoK37R-$a7Z6MV5(z6N9&YY~JxiXg;jBf+Rm;aUR;&&ni8r4>+e>MmCwdBRnD?r`Vc
EBv>AcrE$)e?IYO8Jo$Jn6uhf=2F#29Qfy_5KV19=sTKe9BP!dvH&90sC85GQP%^JSXWF<FBGqF)6QdRHtR+rTl^@N**9cTuX;Ts
4XQvnmH}zbEXZ?bLm-|ZKw~7{d1|~g*fTW=QsBN}T|5_cBwJ3r<)}AU^HhCaQ{HHFk^p5M@z*FxfYnaoE84-|U?-sk6{u;=5P?06
#2TZOxg<iPCZV{8*&EL?&5_4EZNvL){hj;5&;RqO$AA6xV~M`Cjk=qPXwOnJwe+fB&-MXcKh#QnZDpXTb%UnH1yQ)u(#F{|uDJ&s
D;>0Qi=Hlfnt*+a<!fHYuo*W~Sjw0Rvgga7Zl{zg22)YfbBRy6ibOfeAjINApUEcyW(Ntt`w!Vzn+|KTq0Z<skZCfBH}=5`H9pK<
1>q*l6PZ~=THFNDmD3=)xE8|lD<C*mLn4an-qjbHjlYZcCRm{)>AiEPV*7QbI{bv|cirHdZ#@wH@`p!~KmPbwqO7e2xg!rUYBFHn
Vi)`7_M~8{bb()<kyz@AAg`r?h7>j-Urz)5cq3i%IF{}GRUlvfQp)B%h-NE4lCr)_aZENh1&TIGY17US+KP-9S1$uI=Be1CO3Voj
=)=_zsLv;X8Vd<kYl*j3ja-HvP?Amj4B5mhD~)jMX@J2(qBMFEm77aqot2Q_Zh&}e0fgB~AuJE`n9fXsk$oaHIufQelE9oCl33LO
=`$A7<k3~sb>;;hIe%C9`(HnleD%!-64&Tl8fnlIO{Eo1?kwWp-JK)2Y6>7EH;=@kZY2~JLQG``m}Xbgj^jGE;bSRV^)QOn9gU|0
H)C1NAsG$r%mdYu6e!&mMO6z^Af+b_l3S7?y*mL?D{yadwuADJ6ZBRRgIp4CN7k~HfTt=CH4?QGJtRbrb8IRg5&4B6RjEk|a$CH;
1X6Hz5|CL!byni9L~Y8*CSmyV81%kim5xZQc8Eo9PHdY&L(3b%cH$|oJo%6xdiFwm{lmv%ZTARGtulhP$qd_;*RtO~92M%PmCz7H
E{Qj&NJ?oLWVE$FS~cd8zI+(IB4>k_QkZM2jOK4mp_=8HkUk`X(W`!}Zf^)RVouENO91;=6l8TLLt1Gm#1s@mpss+#l{aHQ>LAX6
y)fa-=9hw3CTgfW4fVegA|2HbXUm63Jb!$CF~k;@LrQTuMA?dPHj%&a9tG#BNHpH}ShE@YkkbS4o=j<Z+R!+S?ps9F2Oe?D!3Vte
+yi0n-G_p?cQ!3vDyO-9IWS|mlHNVu%@t+HW5{&TCKJghDgwtM8@0|apz2vR>e_6iO~+Gd_INhL4Jsg_CKHkxWZ;}kpm}4Nn1iKY
oDl`mx)hSsC4)$-74I`@fVBh?aYm*18d22rj$tDmbr2v!uErUYT99k8rUZ)_!ZijGhdqm$+OvWx2%Va1Z2@YMhJ>R|C7O{(EjE~%
(@;wRq;`zZ6x_k&kyTW4^c6Smz00eQJ>cV49tq0!9-36FfW&eKsO!ohzcL@9Ohyu*D<sMeD^#sg(1|ArY}4B~zTjahTl_SR^<Rr+
(=R44^=K-j_oafgIs?i##nJBF*;L&h1vwo_5az~AFqJt_2P071<u#2Ei!2@Htb>rEMu@2&0jbdm0cmL@MyVoFb0Nf|_QaX35NRof
M2iDrT$SLbwUVIxYVg$9k<0T@gN?)&`zYw_L~1JlWqTLZF51Lo0}E;9qOC0Jz;mwMdym`p-R5<t?(@`!P6)(%66+|25bSkkz7BHi
dI-T;Hw@@u^m;m5{W^{fUz@5enaw~yu&hg`mPt9y8^s=Wrh#iRo))c^QtjMWd>>0=E3zP?L<yNy8VE$amzr!4U+9LYntqU04I$qQ
KvcslWV1qu!ySx5&5SB(ge2^BWI-j)V+kY|xFOu=fDn5%_~5-}S?K?28)^{NrnV9<WR3u{oiuGb#G8)Y=H?B@S#0|#O<8}1Dfd6*
%AGe@>GAu#aC{>x8JR^@b+zD?qa|{?7LrW{NH5kw@j^XyOytt8GpTIBgCw@)^9VNkRty`${^hUCpdsbiB&sGIQm1EvmotYL#!^5r
GXwWV32FH%NG~)%AnLeBdMak0d=gR80x@+X$a=l+*fC0LMjf=^?$u)brI3KVlhzJHd_^ZjV|MX3xrx8E96VGOB377@!yQDTa}r-u
3F?uV_^Ay<)i;OM9K6CE$DeZ9ieoHy{}Zk`^pxul-s9c3J`t){?_}o28mcUHK%m-4qSQ)~jkzza!~t2ACa}-P`c9|N)}v{dtrA%F
NCqg-zvV-6h$zh<!Npm`-+`ICNJ-+la&T5vkl;{3j#CebPAeoJ-^U;eM;4T$M;DNoh7m|~RYRi53Za^O5@v9a=zQ0^Tp4O|<7ak4
BzkXvLW}3ensU@c$WjwYUOw?Ll#poj_tb`72*sK6!?_p9b4fP(g5%uBTy^vX&pGmf>kd8Q>W$}E{n-zAdP5iPxf{}4c8Jt!NQzkp
3WozS3mxE^r>D&aGpJ*2CXJo02hFl<nm0Qg0?Xwjv`G#z%`)(E<&x-vDX&uF?Aal&!3pwG17tZZ*pqzZS0`kZ)qo81V|Ym?M7f(F
6*WB)^*#)H8f7YgIA=L>js<&y{-2#ke9|&VkikX#%teId7>Fd-L;@^j;DvJ;VRJ#j++{4irUkt5Gdyrk6WWHUe*Xim*!Pgjjy&Ue
`|tDI)#sRf`$Zm!8XW7c07aPt3L3OvYEePuJO!;?p`x9~6KVUI45k`WLQ200A}ewsxHuJim4)|Fj<X~KZ<~UoxeSn6QVhw}b&y$N
humT-WER^Yp~Qvv%tkUWljhd9(NIeT#G<Ao7%dQny^BPTh;~*%bU_*TD0IX#J%{+Cp892=rkWfO=Bfctql<W{3y6>2iM*-D-0VQU
v6GDIMo4d%24ans#5VPU9(yL+eV-{$e8g3|AMvcU@3X8WdzlpPU2IVap2-5nihOYQnP|t>Fxq?|f>!Q`r}1q@%zOrjs@6gT<`r*6
CW*7DNTw+lQXP6oD6l|ASvmUo08OfCgCqm;lEVgh6*kD}(xE4yf8u<|FdI+JW1Ptj(K=*DtSw=RCmppAg|jQkR1jaKfdpo2NDy+^
R9}NMCe%t3@yJ#ZZ|q$p&ZJbWK~6A}AY`Dp!eU6TZ36S+4XpaoM}l(q9j-X?lIQHa%X2qhVe)yKSVCzPB$bpwrqhgmq9A46MKlLl
X3lmwD_<E;-E*^OZe2En6=jf^Vl~9%=Yzbg1oguRsV*m^VSTBXml8W>(!?S+<XCdR-IWV9%T%;se+mt?+DLM~0}?UINU@iRsHHJR
JH+LeK(rwrLh~!}z7>Igwu*$K&xND*hvex<oL*0&v7V4@<dr-v2`eatsb^CDxeDx~js)Q~#qPEx8(8<H4}{Lk9}2|>F+=RW&9iqu
;5y8Lu3eY8W?()|Dy;@}X+Fg2l_UZ0+vaUW?9gq0mfM;FhM_FX?luTA7T{;1mTOcb+ii!W0z0I+osc}mH`8X(sEQV>A&+Dk<)nTh
iMH)eqTQ!sXs8R%j#<dhkV7K%YLbk)BGnf_tf2tHQAZ-2$j(@k6no{Dqa%Jw6Pd~eQyw0vw~-+9!epZkrgB0U>WQC1K|(cJ5~8z^
Nc1$@s@-ht`S;?+(+_yr(R*CB@fyq6ahDaGdd3^hJmm_^^@@seu+|iz#<)OLS_I=OrZIh!4FXV`lJm_V$61%!tdL@}K$b-Z$t9(b
j9E9OvJO%zFx%G*L58aU%4Z~lYa|&44#&~WSA*EhwIS5om52E*lX%!tiH9MDMCnaLias5Oeje_qfp9}1vZ;*(=9!Vd@XVMs($Op9
oh1;6KMzKxj#cH5Fl6mu{F|vBPGzT%DNe`S9_6lt8syFPt8awr_g?VaeUEtRrfaO~;)g=rvAaCV-3XaQ4k#KPrrMtAGy!)}T~iI3
wk{fLbwE7&P?X&TF<776VFqPw2_)6_KypJL#MQJzZd)xF7ZlQoeTi)E6M=2IEwH7x{Mg11{n(Pj0n|&ML45V;n0-<)Gh~oxWd3N>
y$IaDaDx+quwQ<LV&aFp8I3HKidviIa)X}|{UJ+EB66}xOkN)Dn~?-#1`I%c2}OSMm#at+&T$}Kss$TZ)s@c#^RcH~HT8^Q|0CXU
{c~YzKBeU?P`GFnD;u9=Qo8}<^|g>*gnLy{0~vUQ>r5mHnKu)^r>k;+vd#%pc_g)UkR~=vhs@q$SbQ^{ZMoya`nLPgH5Y;HdCJ(H
SCn<{@u41h=_JUMO+1v?Ka&iZN=YK|?7=vT;do|$>{}puU<m3+V!>43FfXe0#8<Aw9vM+%F)!(`o?PuaZ^)>^e$+H!o-mSkIo_C$
oI95qkH18Jc)~OGJmT7e&v@Zc)X?!gta`^uK6LszPe*N!D=>kk-VN4<5@;LkWx@7hh{k-Hi<++~vw*sx9Ab(pAg-zlk~-$nl;&2*
n&F0)#X7qD7^maAJn6*QK-Rn|j844o&6XSysMwNCBrX;4EK?Ehsx0DNn?bw^vq?z4j>K4<;HR;@t1%c~V~jTNSDQ$%-a-OYCK8K3
kHj+sA?F05w#J|iD_gs0(SmW7)7S(Nm`mP02gck`diEu^WB+uApK}B9i}Tncu3vwGRqr~(Gmt?;(OWdwyA`W?S$$V24Vv0t8+voG
6Vw$>FxD4=qOJzBU@OR4Yapw)nWlFa!^qZPy5WeJ9k|Tc={sV!<V-O0DoiJZtHQuG9te^`74fPx5{Y|i4|9pwkV*t&8u2Vg?zY(>
RAC{W890krqmM#QymQebP;WetHT^Ya5@WET-`Pkg_9>yH3iQ*5scpt6EkLGBK)se#)Pr&5e%AE<YoXxKU2Z!10XH0b$xF{Z<4wrd
xkHO+jJ*(2F{jCD>S1Vh6N@vT9%GJ{yRoLqQZUvPVx0vLk6t3JXa`wGAvo9MQ1?V0ojl{gR=f{v?=3Mq^r@IFJ08rE>XJayoB|6D
hf~k|T;f%VxwKGCyqr`227z;GPA8s@9O7$NAz$i<Z?2B`;JkWe8;Dqr*&cV%KffG;%uW)DToW<Ht~j^p_}{m7_fy@p9$G#&k5w#M
#5%U@<$Wiw^ZWxhxq8oCp0oB0(;s@qE3m%dE6;`GhHgl&ssnXLH;qLvw$+tDyirf4cr+b-I}}+_jy=pNFNBn)YDk$jNUaNuv~PDb
ZP^n?*Pr!ZYfpQ#6Hgdhbkmo$?u*5&m<)<)yc*)bOQ|G2N(J%M<lvklqm<~7kyD8TeMB%$JwHn!0jN1s&qG4gsEJdvh)fb}c0p=+
Eo7EeLRNJX6gAe-<xTmtI$s0v=rN5;m$H$4`}xeH=Xn2xCxZF#eXiSijb|<1&GL5K;&tbrbL-MAEVpkKEgW0QQmUFE9CgysTuxO*
M$lC{Ar6@_y1ET=8=Il1y_#x=YH9QFA~yeK3Tr=@PV+Y;(ZO>8wDoWl-Et~~IYy_R!DQ0rW$84#IuRnQ@gxL2I1F=_H)^2RfEmZE
B%b)*3w>0`O+!}6Ccc{g`;0BjjCwt_bGUz@Ru_6}4JewrsIhN^7U<Lv8XP9#KEWbCX`IN=+)8VfOt8LP2l?ookA<2`uLM2nrE+3F
vmdy_ThBb?B~#g9&N7zQHB7^7#Snpcv7*&Y3o4LJuy^v#VVco7gXVONQrA!qZQtQ$V|SEn@<lS6doP*IyBWteUH4;~&iXTRpA4cK
<<Pb(iZ(3|pz{xV)6$hu)FV5S1n4y+aOyc|W)=xUy^5)xhQ3}7o+=gb!MZ}x=i^+Z5brAczg&Y%?uVLc?`)@cZf_HwJ=rHde|)L1
Z}%MD+gV0s*;%A?6wfqs9<5ukfel@KE=;@eMyNXZ2tED*uQ>69mma#wTaMk}HEZ`US#|R}ol17tp}et>8Y_|M(TDN|yQy_yJuR9n
qm#FcY{Q2+yyuLHExeV+c7Bn-7hg+ctIq_mzV$KGP_G8p>QvgaNlG=fkzkw|2D*tD2(}gwUyF@+>9H0i@-t?nFl#Y-XBV=W6C^ou
%;i>+iu03QUJdbf%<!m_0a)L;vulJue{o#$<(>87?;maye|%}3uyNyh-aa_W`nPW73l1IQeY=nF(W}pdp&K6xofn@A({Wa3+`?MX
+q+NQ=IY^v)IM*L8Ale-ltL%C+8e38tCPwa8lmHmiB<1W()o9@*wNp_^9>)%_{doq8$6cGde3IC&Mk>_#;OpSGn@j%noZ(5vY>LE
l-6wsraAp_kkgt3A*g*)^fe#kMSmmu0BVId@^S$BT_`eNcmZZZH)gu}E|8a$WBw?I6n8m<6%@hYnWgNLF#~_tk;9&L%GrTxH678*
p|`G*c5dFzSDe2fY`y<V=s*8hs6Y9b_uu$Pn0NcNu>8p{#C4e6txGpE-P}p4!hEP4T1a)%`)KuW7ge`3(Ui6(C|r|IwPQLubS8<-
y(weXbvCM4V5WvScG|n4h@HHX%Qqe^X0vwa*yssAI{R1{?b@78ZJ2-KnzAs*%SeD)O?;7&r=DMjVTMgEL)OC?ea9!+3L-`SN^hS@
(;5fx{uZH*V|}PA=~&~Ji){So%{ly^TW$Q;%k5lWKZEwV%ye$0fwrz%!@9Qa;FEXX2*dAP5xS1<=3SRx3X2|pAsqkWC-KrpUkG(O
Px1cKcer!eR+i8{gJ!k&(3;sjw0K4vEt}U#H4FP_#|{TueJ6q$R=TNbQ44jBH__|&`h*`on<ZYqWssjZG>^Z!-yqD|s%6#@6P0)O
(4tutG`B|uz59b`n6=>Dv)zdNVhGDGgD|6=_^2=&;Qqy+=7*!6q}C$mwGYxv%&eivpHU^%ps#7BUrf09<Ar+m=`uUtH>Zo0yBq16
Y7OmZuBC-bwzHNso7v2BcZAFL77Oe4T3F4had!0KJ@M|hzZ38N<Tv7lw_XcN?!6TpEA}(hjK#EW{v5Vx$8>(;cn2>XuA*t3ZM0}@
JLX&`tJyq@-G8)O_`|2W#80j)5ay3}u=h_4@QX*M^UWLQ^OUl7^v6zExp@}fbXd<0-}PjV--hr6JZnzJ44T<Go%&<$3wp<pdXnBe
otoyYWO>sDXkK#{)wQ-$Ir^`^4H?B*2osIPba=3zof|4)hq|1s0oi_$EsL(Gv(TolK5Cr5llAUB#fSFo<J<Q3@eO;M_|W!YwrJZp
?>c^w&wus3c;dzP;u9~QidXGe%$1$pbosW~d}2ov8{gz&>ed2~Ppg2ryUN()zES?|i<RR4db>)z|G-Q>YjGQU|Husf>D3WI-`YUc
gBGY+lR+nsXS4U8C-I3ZoE^NA#os$Wn`hK^fV{PzrX!1c=c-9UX(I$FFsBxlfeLrtIy{GFRic(PHPg(>N{Dt>L5152*Jf3+UoUsy
e5&}yIz25n=wNB3o)(o<QA6K2HIJ-iP3v~DIh%UfqKyq~&G{m>`&t`+|N0)GWz9;~eEm~l=c^CJ_uii&ET1fADdjF$wtbXuJ3PcK
L)CQo#xB+~S;@8>sNui9HCuRjbx`P-*Gv!Y>*sgQjtIMV_4A7P3OapvBt3Jth;Kb^VDH_|<Kvfo*~oDzZJ0Dt!*o5QlvF?>?o(QA
8-$w7Bne;rbMr{})boGz+cexaS(zKMFlT8RY9R!9Vx-DUKcDa7zZuSCpY><4^@TY!L0=0=c_lEcONOH23Md&_#AdEp&9|Oe&v%~c
=ZCI#@V<$DHneg!TXkR=AKSi+|K|B@p>n8>%F(|y&GmG0<1o8%f48t;_ar}kajh`0W&wM2enfbCwNp5IqL16Vn`zVRQo7)PjBUT}
%`QIxcK3A>pSfGlX0EcZi-#Nd$^Fgz-nCX?@#<z)HM5pRS@furS|YWZA*#R(Nmy^BB_E>E8>X_I6!Ta5l%^CG;|})GRP@`<N(a@u
+t6G3A>7gnDfTY#H+F-<TnUcaLE7Xn!Nzt2UABBSyY=x)@zam4ir>F;M)>T@SCZFHcZr`pJu3d>$!77|?Sp(^*#KLzbrEk_v79a3
vx9HFc3F7u>22|qTN{Mqrxx%PtJ~Pvst&edV=t>)BBRUBdb71RBy8SAPrCA80b8?mgzGvR=$U;T{PMwCe(6vRZ<|?1V~SmvV@fgm
=b^XiNqkum#JXKD#mLE(jSySb`0n5Dqj65t%WJ^cJA+z>=Fr+br@6VIgSs_&(3qDFEt(W4RLH?D&xA^AKEw{4pxW9#x^uXOefIVP
$$$Ur?;ij7$Dcg@^B;fl`1tKB$p_D_iZ^VV&-d+}&Tn2G6!zh6F5I(*uf1?q=-aTC%{+RPfAfpI;%Aqq2|3j^XdTD;cQ5Cw5B2k%
NA2v|g(`mcZmlqXYZ=?JXD*l5H^Qui^=$2yYPMjqiY-~)$~>K=5a_gnebhkZGmMbXrhv#g)cm#%n$|r^Q+vi}l)Dbn`{q&Ej0u`K
cRkHnevnyK?P2wp1DZ$Xu!=ZuGM4QPE94@mPWB~(sS=p2O8`rGH+8j4qkHyj<e&fTpC149-~aIV`R9Ln{Ov#f<njAI{?6ks|NfoF
rK=}}Lwm>gg|jP!Eywo?=RbHZ{{E-$CBOaC50d9^-WNZ9yhG?;vxN0c46+&P$JpsxmxPCpwhG^VI3|95e?WL}twor#tckVHX{3#F
y6K9Q_3YfXW`1%<7cZaLLlY`%!O~erRnv+gu`UBFJt<)8&xG{3OR0S2PL?vhn#Qlc!XhTmGv9$V)T?(n756Ts;=W}xbmAn7TaFn(
l?&||K`<{b7@9J}p*|xVX3PDcNu31d!6kJ1<T_S;<x^q#i!a5OzyDG4_@|#F?|t>9`01a1lsx(Kw~}k$eJcLwr|%?3p57N<`tX_f
`R~4!y!pd-lHdOO_man7ej>T>`AhM!Z=Q;GfBjng`nSK3y#407_>)gBh__zcC+xqqOIUbj7oT%tGoO8W7hiaG6Q8wbDc^B&E6-mv
#w_CtS^fAd*1BjuODZ+O($QGDZajeoHTFYlUnL|C)ziTFr>ShoS{gBDI}M+^iw4fvK>cQIqLQw~RNT1`CQvKY+B~p3wP3btAPYI%
YEy#EA_tqh6h=`C61Lr7(zTaa+Ri&H`{Zk$eCRQc-g%mZ@7%~DF6?0`_m6SK^K-oD%{4B+w}+S9I>2iloaQwTk8$(e{akr>56`%^
j=3Hl<qda^@)?gV3AJ~R^0p@zg@zaJ3$vf!7uLUdBd)x2mpgCV;>%yZ7MiYH<%ahz@SgiOg(J_73YooSkUi4@ac%VwHoSy-v<?Al
nFX<9b7<<E1vF&(a_ZGQ43hd8;Mp=4{HCv@Vbdq626d*Q$wiAyiD1;GgVUT1h1PT^wkCtVss?iV7t)|b2WarvZW^*+FO67!oJA}-
%KQgb)1cYwsdRFZrX60%vhHqU8L#*7+}GQ<`SlL&etC$ipYGwZ`@5L*<|d}Sx{_I+Y{0rFdCT2pyyO0S-f(>>AAEF>U;kvSaOQap
Kk=eR*z~-fPdsemt8dTY&8LdlirYqZ_CYF7Z_fnTTswsHc0yol6?m4FfLGIWNSr;53Vmy+-`wrgqh|&69#~KP2G`KQ(QVXga5D{<
wS_iR8>qu11FbTRDCLR7X_Z5<F%eShT0n&Tmh>*B{<GFo?-{FTz~Wta?W6v4Hc_8hOK?6$Xu{h0G;`Y`7PEae)f`{OdJm4U8@Gpq
7jNbX-76Z{<f)nb$?HDh)yo#)>7y>;n-2$tD<8P{mS<t?%F8JJ?2}}E@=h2#_e{jDy%w?4k45a{T`@a)J%OFOTFBqKzD9_vh$3mN
Q4rIZ2F2@AsA(Vy(gtmixM(`{>lp;zF$`gSGimnxxzwX~J(YAU1kyAHDP4oKwkQK!_DnDtvp{K9K#5ZYrB)fpN=rdBYd7VycT>sy
L)3r#7!6)>gvD>V%#ycXVF3$PQTdj2OnrJgb6(oVTW+4_eNV3n<2Nq~3(sxkTi!n;3?JFSi#9J~6}wlk$%|{yzsLB2?E`$xrh0bz
jE-Npl*vDPGA!JAQZ4L!=*#v#2w^uqlJZ-xz4`U0S^W9KLgDf`8}~6rkT9nYNv#%<vW4DY>XLwAL<+`bDw;6l0HLWL!lw7r0IZR9
jDpZU0;1-*VDD?D74{4;7&D+CUkSz{J6KJbU^k_M%BBJ3)^kjI@Gh@C_#R(!<DsBlvybuNHIywmL4%g=rpiNSnCZwtR`LE>e)ETK
Bo}`8QnKV1uf(PIuW-ec<Gk|8dH(RnZzRJ{t_sB$Ht}6g&kG-Y`>EuE&+dp{y}T^`=;2!7cW>H+KY!mXe)Yy8ynSmF9(=0e#~zB<
r6&RW`R88z>SrSEXA34Vh5jU|)QjXa`4Ck@2t?U}NWtO|ko87`e_IXs4-Zn-KMUyeF@V9<6lU+F2|aUZWq}IXit`{HeJ{MI30jNr
Yqu8CaX!!e`g=+Du04G9<x9ff{_%H@zy81f>2c!qXX4Y}{6X^OPk)m<`s3duU;q6-JwE#PKS|Dg^DFV;-+V1T`|TIvBcFdL-u2ld
@#fE;ia-1C1M!ouUP(5;x+v`b_>y?=$v%Gd^W)-weY;xx^B*T9|N3dM_)p&qi2uLu=ZL?0>k=Nl)d`ngrtzDv6#VSVSibi~1PiwL
5~<MxYYT)JyBCQz`jNPN2{H5sLLSza(v}FSWfqz-UPj$}wKQh!S{kzY5{un_gDsrh%Xaq^GxLrUOtbAYTiad1)(+M)+v)54;4i-t
-+cZ=yyL+m;r2Jbl6>-q-$|Z*{ki0S{r~^;_{)F%+2i+LzL5O+<747~|KW|~AOG{;9zTBjwdBjMe<^wWhu=#+|LH5q2OnP-Z+dn?
Sn=qjaQ?IV;tlVwLmyblZ=agZzj(S_eE-e?;g28m2!H$K67k=@Tq^$J@gm`iI}^fx{Ax`6;!&G$;Jqe(@$qaSt~iB6*`r95MIe4M
CW^9TkmQCEkk!Y4u{{8i+@3_%6#=TzXs|Aggu?ArRJL&~%iDdD?OD~s=T9r5`Dc%D`>iv4ad$bLJy1g}_fPPG$LDz2u9d9z&IRs%
eu)?2yycwTzzT01=H`7XSmpbh`0|IV`1nT;gtOm$A-?zJXOcI+{!;Sg-~Z_G&9|RRe*NT<_^a<emYlqILHO~9uO+X}uNE%9z9`;s
Zk+GEu}zqB{s_PPV6$-L;a1_vtBc|lyUy?nXGZz0%R|Dx6Ki<O_OpEJ=}kPUq!J8G)ik9<4FU21B5UcUt(^tbHrS4tHW`xa0*NT{
ClOUaBz+(blAFVb(AxxYD_7H(D~h>$u!V{iE~cW<8L%EXX`ru^iZ+Z<(fY-dteQi~uC-KjWIYYKxSgfm*~|=AR<Xie6Rh*Y+d}mR
7kDLlV8P=nJQ+Ptd3h5X{Pe!C|Dz+q$A3OAdH%yg$?3Q6i9h|_1IaJG|3vcjZ$FbfesM(n(?5Rlc=6L0l23l~spQB1{L$mz{{C+s
U;g@2$=&B?#n+x+7q2{dQrLWcr*Q1rHX%@{Cc1_qNUJCZ|LialV>5%Ru>gt&x@ktE5mNGjM4P-xN?jm{u8SkmE+vR(c0uK)b!_9j
MwT;g4)vMbL_J66(bJo{_{j81>UVA(3qLW=f@YUN=-x#%_{uJ(eQ}nz-rL2UD++1NkqLI_t7qc9U*8iic|9r2`RI&L_wuGt`urg8
eAdkuf8NMfzUbmp|4+fPR|Y=+ri|5Y&ZZNW+xh8dn}yduo)Q1gzn*x!{PKbL?XT}k-u(WB<mGo?O76Y7C4Te!_r#Y!-X`36dsw{x
*&;z4>M8P1&miG>nZz&NL*x<XDe}xqB!0?B5}f5tf)x@H?Fc3EVJ&h^A>=N!(8yU<u&&$43RkaTUSs3bd+ACl*}I3$+P;yS7OiAn
YbU5_O$m)d-^m<`hrIoE+IYN{b?qHvw%N$y`}<k%nI(MwCwqkHSB%Uso(4@9+F9pCD;v3x#-^Rqvx4neG`-g!>JEg{>b>#QzDf$V
32*4#?@#wWZsV8VEEo2FFh^K=xt_1QTFcknuH`e&6teNh8n)<u8e9J|hYwu!rZhw>3RCA1Mbk7IqBaq6RuI-G7Ky{7MFDC4BJWhO
$Scc36ke}~%w7YeHu;j+dLL4_q>XBq&ZC|S#wpvlg~Fblbl})7u3taN;>L=>JeCZ(!{Lz89tZ^sgF!PZ6mok*!8R`$66&K#=JZr3
U8SO$j&O*?9WUD)L)}~BseB+B)PsqT*6BmyoBc>+qbJcX3x?YL@w9MB2uwc|M#rzX*n$V8y#GW7)69&7%E?H&>}~?9+mk?7KXmX_
PmB1pTj{L!NG$ctiXaf_De_5`5#Mwf@zI78FL@;K&#WgwxmrTwsK_sci;}edBv=<hLiJuGvEG*?R)mn;fgA{1)I%j3R#4xa8|dJ{
rF`1{3f6uki<%ZjLyXCf$jbdmdWkoQuJ9z%Du3c@=ET?FL&7TpiL@wyq^Kk$vJ^kt>PIpLBEZY;PrQsFB)HI%#5Sfv=Co2s>5hPm
ejiZud4g%K54fBCVg9jTI&>zS2AV@iMr$DGXW+eT2?BY$FW4udU|>Zwt(=Ua-q}(jNe&i?lYK=~b$X-+izKojkvJw;<QWkriVgD+
`NnvN0@J-kISHJ|vb~6pMM@&%z9bvZ6k8TR!kQCE!qQr*>rI1#aVcmQheAv(dJg(bq)tNo@<WNgGYbDMoOqhkNSMQy$jg06ZdoAS
Ly0Ip-GfAG{7H!3pG2#Dh?gOp1UbV=Xi+ptYH&b2`f;=gNRnGjGIS!6>Hv~bD<Qh!0EjO3CP}sEX>K19YM>;t!jB|1OEKH}5am!X
gjgeqcV@82R~9Jp%?u(!oR3Hd#XZFO0;A$dsK19OTINe6kz$cwnx`l_Q6iG01c-!K{GH?gk<=AH5*xfoe2pi`a&RJb`jU_$F_F5k
C;9%wGtWyT*2;)?fd=afAzr#D;-!*^g7d}1E5}n5Ad4i@G*1$p$V9&BzM|M{KjJNCq5vD}w9QJq_1+{DeL2t`Poms`B&kjb@wI6X
>IlT1dyz1!2fj*40De}aHJZr!rqiVUc{H{ri9{555}&jnk#9<%$Unnh#DgRvpBP_}cap!zGdWb`8<rsQiSiTqr2C5klYB)iL=bt!
;w-28h$NYTA|b&?6jvHSVqAeF3~PyUdl7#;zfVpW3DSm=pnNF_(&0Iym`IWqAd+MUiag|ABJW%;{F;k|j8Kt}K7}xuk0`*9O|sfs
X?Alj4b`R-F>1M&A%Xa61W_O|mcJ#L_*r8~_Owo#Qc(<k=1AgUO((v2;lxjuKqN`QB5zqZiE-E<ra(<1>~X|TArbu_t%iAH"""

raw = zlib.decompress(base64.b85decode("".join(DATA.split()).encode()))
cells = []
for i in range(COLS * ROWS):
    r, g, b, ci = raw[i*4:i*4+4]
    cells.append((f"#{min(255,int(r*1.25+18)):02x}{min(255,int(g*1.25+18)):02x}{min(255,int(b*1.25+18)):02x}", CHARS[ci]))

root = tk.Tk(); root.title("Waterfall Boy - Python")
sh = root.winfo_screenheight(); win_h = int(sh * 0.9); win_w = int(win_h * 0.8)
root.geometry(f"{win_w}x{win_h}+{(root.winfo_screenwidth()-win_w)//2}+{(sh-win_h)//2}")
cv = tk.Canvas(root, bg="black", highlightthickness=0); cv.pack(fill="both", expand=True)
start = [None]
random.seed(7)
parts = []
for idx in range(COLS * ROWS):
    c, r = idx % COLS, idx // COLS
    ang = random.uniform(0, 6.283); dist = random.uniform(0.35, 0.85)
    parts.append((c, r, math.cos(ang)*dist, math.sin(ang)*dist - 0.15, random.uniform(0, 0.55)))
streaks = [(random.uniform(0.43,0.62), random.uniform(0.30,0.70), random.uniform(0.10,0.22)) for _ in range(60)]
leaves = [(random.random(), random.random(), random.uniform(0.03,0.07)) for _ in range(30)]
RAINBOW = ["#ff4646","#ff963c","#ffdc50","#5adc6e","#46aaff","#966eff"]

def draw():
    cv.delete("all")
    w, h = cv.winfo_width(), cv.winfo_height()
    if w < 50: root.after(50, draw); return
    t = 0 if start[0] is None else time.time() - start[0]
    cw, ch = w / COLS, h / ROWS
    size = max(6, int(ch * 1.15))
    font = ("Consolas", size, "bold")
    p = min(1.0, t / 5.25) if t > 0 else 0
    for idx, (c, r, ox, oy, delay) in enumerate(parts):
        local = min(1.0, max(0.0, (p - delay) / 0.45))
        if local <= 0: continue
        e = 1 - (1 - local) ** 3
        x = (c + 0.5) * cw + ox * w * (1 - e)
        y = (r + 0.5) * ch + oy * h * (1 - e)
        col, glyph = cells[idx]
        if glyph != " ":
            cv.create_text(x, y, text=glyph, fill=col, font=font)
    if p >= 1:  # moving: waterfall + rainbow + leaves
        mt = t - 5.25
        for i, col in enumerate(RAINBOW):
            rad = w * 0.33 - i * w * 0.018
            cv.create_arc(w*0.53-rad, h*0.80-rad, w*0.53+rad, h*0.80+rad,
                          start=0, extent=180, style="arc", outline=col, width=max(2,int(w*0.012)))
        for fx, fy, spd in streaks:
            y = ((fy + spd * mt - 0.30) % 0.40) + 0.30
            cv.create_line(fx*w, y*h, fx*w-3, y*h+h*0.05, fill="#e1f8ff", width=2)
        for fx, fy, spd in leaves:
            y = ((fy + spd * mt) % 1.0) * h
            x = fx * w + math.sin(mt*2.4 + fy*30) * 18
            cv.create_oval(x-4, y-3, x+4, y+3, fill="#78dc5a", outline="")
    root.after(33, draw)

def begin(): start[0] = time.time()
root.after(3000, begin)
root.bind("<Escape>", lambda e: root.destroy())
root.bind("<KeyPress-f>", lambda e: root.attributes("-fullscreen", not root.attributes("-fullscreen")))
root.bind("<KeyPress-r>", lambda e: begin())
draw(); root.mainloop()
