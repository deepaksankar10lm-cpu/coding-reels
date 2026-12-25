#!/usr/bin/env python3
r"""
Her eyes (colour) - dense colour ASCII, exact trending-reel layout.
Save this file as: eyes_bindi_nospot_ok_tk.py   (NOT .txt)

Install once in PowerShell (copy-paste this one line):
& 'C:\Users\dell\AppData\Local\Python\pythoncore-3.15-64\python.exe' -m pip install numpy Pillow

Then run it in VS Code. The window opens black, animation auto-starts
after 3 seconds (no SPACE needed), loops every 26 seconds.
R = replay, F = fullscreen, ESC = close. Screen-record the window.
"""
import base64, io, math, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 720, 1280
DURATION = 26.0
COLS = 160
ROWS = 100
RAMP = " .:-=+*#%@"
BG = (5, 5, 20)
BAND_Y, BAND_H = 147, 448
CODE_TOP = 710

IMG_B85 = """
|JeWF01!$>Nk#wx0RR9200961|JwjV00RO70s;a90s;a90|NsD1_T5I1Ox~M1_cHQ2nq@b2nh)a3=a$n3l0kj2@Meq4i69z5fBOt
5)%>-6Aus&5dYf%LjeN=0|WyE2m}NO5DN(l5D*X$5D*X$5D*X$5D*X$5D*X$5D*X$5D*X$5D*X$5D*X$5D*X$5D*X$5D*X$5D@>s
01*fQo&w+l0U`hb5di}c0sq7R9{>OW1pxs80RaI300000000010s{mE1_uZU3Jd?l0JRVR0s#X90t5pE1q1{D00Dgg0s{a95d{(<
F+m0sQDFxnaTGFvk)a49Lb1UWQqk}vGh%Xr2?`b$7#SKRCMPH<Dl|1VH#j*uLqtVJM@UIZQ&d$}S6EqEV`OD!XJ~0^b98lfcX)Yv
gM@{Khlq)al9QB`mY0~BnxdnmrKYE-sj9NGw6(UkxVgH*!^FkL$H>Xb($mz{*4NnC+Tr5k<mKk)=;`Y5^7Hid_V@Vt`v1fL9{~UZ
0RaI40RaI40RR91000010s{mE1_uZU3Jd?l0JRYS0s#U91Oo&I1q1{D0Rndb0RjUN1O*{61`<J02Vrp&A~Jyp6he`qvB3!=Gg9ys
Vsg<679=#`CGi&+85$-hC@Cs6Ha9pqIzvQ7Mn_0VN>fx-R##YAT4Q8oW@l(=YIAgTc6WGrdV+(5g@%WSiHeewl$Dm3n3<ZQqok##
r>Lo_va__cwzs&sy28W6#m2|T$;#5x)YaD4*xB0R<K*S$=jiF`^7Hid_V@Vt`v2Mh3<CiG0ucid06zfy;Iq-C*Y3QVPx)v5x&Hu#
E3tbF>2Rg5?lg;klRw9F)n`WV`Mb`SZ5P>eh=1ed{{ZE!-E`?;VfOeh?yY}u2ktDbf7t%@a@4448e@DprkxhU?e})RT#|Kz`<0cc
`P$X=c7k4H`~Lv$)V?Y4Ik%QOR{iDQ{IIsH=XrE{U$VtE{a;c40AK$AOuyNs6cYDIbsba4KVj11<`3LJpY4BoxgQhipV{^wVTk#T
^Zfq+^wq1Ozna6t8fTkz{=fVG0L5HYlFg~=f7`mxfAuN-)vb)puMg=l_;W^mV*ddCKkmQs64r8CeZEh(-9`S7_aOb}->G#SLS1A2
KF8TCAgvueCDcFC#9mr#*$RJgKfV6-K+&P6!--5@SN{O9S~}LFjgkKV%TM(QANMJbHLj6k=EeTLPq|ez?L_?dcTsP+lm0zl_!IrA
gF<(@y3;Lxv8)eI`2C;j{4`l!%VBCX`vd;J{d@la?6mkHh;PKcXV3e;_WuC9)t9K<T??PG*hS^X{rZ!jwKdiLxg>Vde(vA+%zxb#
m*PE6Tg#-<^sn`Y<o^I>C9PobXm$@Q!_U8-x!BF!xa<CrKmI#f(=kID&M)}!if`SIzW)H<YUnI2V}j{4t55EJ{r>>xlK%klMyl!B
e#vk@c_)|u0DL`Y-s+KQ@a8|9f9P#aQU>f;*0p%F%Us9)u>6*=R~YGaG=^KF`^w*z)?GaPt5oAtyZed%06y`5dbNBZq1ws+027^0
{yn3A+^78YYMyRV6nTyR0Ehk=w$dU00EC}ei0?n~?3K53sB1ns)hD*LKfB-m004@ptoQyUzcx0}bN4<^;ICEi=Z0;38yZ4l^Y7g}
{{Z^s{?woCdRHB4ho?rF2ZKBTW#L~VSk`>ItxkXV^|k*1o?q=XUh#L1qVT7gX<;wg^?R@5{{Ws<i{j52{{X@`XT-jKw|D;l0{cJz
0A*fwo*;+A@jkt+MfTh0{{W9GU$6YMlDU1HtDO?5?9QZIXg(OV{@?Mv+^!$@&{==WTc-a2YPp?3{7>;>==iH$i~B1<wfQXJA9rms
8#!&Y2>e~+>sd7&Zu{rc^q>AXzum63?>b$LzllB~U45fdpZ-CfABW|NFZZi;`=UNG3inmg{3GO@Fa9Q4u}|E){{X7D{{VOWs+U3k
0E&J|ykp|uHtSNl{{T?~{po7Y_C}4Ni2P^c>3`Dh{&;l6{{Y8--CEQ5f8cKtd{o!4EjBd2zjq(%ETF5oJcjSXFNZpZ#JyAg6CWG-
pJ4w0mn}XI^|u)Q@AqT>0B*fIQM0kW)mKP1(fJxbQipAYm;V49e_C6Oe^1fnPlmq<EF{%+KlL+S!}EXNKj#9wT_eL@9QZ$_!K!%j
>+QO*{q>fazxP)1pZRGw{PdE%+Vzh@jT1voQ=@6;SeN}3uHo2q2mb(%o1gk;XAk_bPx@<Cej5BRzwtHC_RZ1zE|6adKk;+_04$;Y
^Loo$9tZF)vGEI3{{V#d;ytCwu(<yKkbao|056^Y09`-2o{3)4t8Hr^oj2|g6QB8JsH60+F12&fr$)qDPJv^kMwZqVvBLyEay0({
(7)a_B416Z-ASeRbIX$AKlS&o{-V?W0E&P1e>$hK{{X~r`C5OOW2S!`{$APcKkJU~y1(uIRnl47>3U_X8dZj$6c*P10P5qe1Fw`c
?+#dLJH#h^^FN(5&+|00{{XfB0L0d{rM0Y)W>~2${F4{@p;IsJ_DeVK5B&3?ZbXE6ZD5bfwP>S1$MS8Zvxe2jn=DcP0Knv_KYMUI
?EdfmdDVG8*2fR-qw?yAED3GA&)q{V&-&+6E9{B<xxeqUq0C43F<pM~DY%yymR<5yh-aVnfA!Hv9V1;wEK&IpMr1t&Wb580&~!OL
)IWW9Kl+GaPcnI%{gf4pHI~2PK0HTvCWl~t=AUan@7w;nN&G+VrBL}wn(vJz)cpM~!4|Py+**8>S5NZV+rRr#e-nSOzcq60V`Jf4
OTQC%ivIx5zW)GOJ?#Gg^2tBDANOkBqvHPn4tP{YrWk(CvVX`sNV0=;_aE&nfBP}7Kk=+Op1Z18!{VX#twa5NmxOI({nTId-tJH0
$NlqF?8jp-#a<}B@obin+UfT)S>68t$U4eDmg81`;r{@xaC*0T>bxc3B=FCf;%^hpZ9cSN=5P6TvWxq%{{Zn-siA2aKZZ>HDb{rh
dyP(bKYxAy04$<G{{SrG{{WtG)d{ZO##b;)e-D$SLG#+#Ki|8@{Ir|>pYEklxkfdg{3X)Is9##k9+?a8)9t_K;~(<cPxgPhwO7QN
_xvLkzFm*{UHsp`f903^Qhh6W^HVI>QCiF7L27@~br1RX{{W_O{{VVl<z99F00{-H{{V>NwD9JMCb_6d{{SAkY#(?2yIxEG04&r0
07Gi9<u~+eEib{AllZg66Mp*Vk1~Jt^2&dU%l`ZS019>$&0gDUKNh@EX=AGCcOy!*b-IH>&oatB<d;%(^2hgUuhM)OtoXB4oWrf!
-)fM2m%69kv(fYa04!}+{#sA|-Flvj;f)KxdN=lcpf;BAr|;&TP14HW-jYw^rb)`^pADMBRX!oq{?B)<%9{(1`1i7mf6F^{Z@cc*
k9B<}wD)?2uB-M<6G{yPny2u2zr@i00MAGM6|K!jP+uEEclNw#UJcWS`fj23TTo&D04(GF>>u84{{VKn4G+S{RF2nKy3%8`(=Go1
<PoHKdr}qu0G`q>{Ph0srDM!&jIRrLPCX)PEqdy}+wj85%72-ycmDv(X+OO?_x|Tf?lb=YOuV{h_I$EUKfOClo>?s;mgw)u+5Z3o
u6vq|YikR+UP(-8y*~c{`$CoHzm6~7{OKZpa;4w<uD{1p`EvgNs?W*&_~fS(F>R-|jxXL?%l@r?N~HR2uiM^RT&MdLJ*1KOSe9vg
%9?mBZZ5xd{{Ss3PGY4JNeRq(F@LD<{rab=Tgx|*eJoM`01P#5%3)`1G=5ZnJe{f}n0=SZAH0u#^!zJ6V>DyFPO0{2zjr5*vHt+r
&0T#b&$aTe<@=RiRK3w`uAct@P@Bu1>DOo8X@B4<wKc2j*Z%<W$NM@5{{WWL{L}vcz+>pYjU#vFHtzPrK(x1x?r*vLAH@Fv@E*0F
Z4SMvUr%-AT<Ds6{{YWV`1+Us0FBm`m7v&Z_iuC|mTS+LJ=N3slE3^5_<ssDt!`Z(MN7D?KG%12{!N{){QOS;0C)Za>+MuYm#FC0
FahCh9zP;IL;gZnS=}gu{if@>Pvu=w!cn2MiWuO54#fWebXIPQrAwvQ#}(ASXuF;K>)HPR=d}L-{7Czvv?ud!Ch7kGT<Q$ayCTQ$
jwq2n$t~CVygFu?<<0g~{m<_sMMwVtZ|12t+JpPgl1={r>%6)KQJPQmT={>y{{YbH6pAqy?`?m1{{Wy>@ez{S?KT(RYTx(M)~b&x
IK5t;#<A4TyifIUOa84Zp42~ib>&4}JkwiPTHRgW%N?X)KY2XQ@+EM9>Ygqcus1qZkth7be(lxTf72EJ0G4V008LNfM=LDD*Y9PM
#(Ex!qj`6Fgei9<<NjD#FPHbGZ~c<C{v3E@T4^^r?akb?-RpC`$J%HA09*D^^2ERFrao+cwN*8Z2GupqAHdo*r`ZMdjnHtPc`ba%
{P`KbzTtLmKi;oOI($&uc~L{;M+z!HpX~kJzm+p1inFsaU-*ts`RAytBmMzx9an2xTm4ph-2VWh*)Q2s{<{6?fB2fcYd_fhIjZWz
pE~yPbpHURujYACulxw@u4l$NyuJ$XxAr}SpW5|#ttIl{{{U_O0M<y~?C)>JngfKl&<~5eP2pWGJcNec_ryAaf3YmzyI;n=au{|?
T+hQj4%bHUM!TlN^Zx*5>2`W=pZ@?oW%<0;{{X(%{{S7XlUllmM76usZvOz|+TA?E{pbGbulq#&qOP!@X6pX{@iy12bZEch(@qPh
>OcEJKll;({{ZcsW~4J+c(Yr-^1tKJEv%FN`QIo0jIG}dX;Ro&yXqhE5WbV`SKsVAe-HctK2P`!W_Wr}H&1*20KfgEbv@Vo0h?<7
0OP8)Hy0@mucwQ1=U1H+KiIR{=kMzO0A&9FzV0(#uYdlT6?wb|?AKyDv-`VEdh+^D_aTpe{>@a0WUUw4{9O!#{(>_90OSZi__-^$
j?2un{{UV804(bVLb8kdQqmm$@(nxfv;P3sTZuP+?6ueltWw$TrSjm81m5od04k+TLB!^!fRf@)zcqO#p<q5Jc(d%*hyE#@DIzzr
f6z_*#{JxX^vgYcYtg2L>*AC@xr*mb@Tva*mj3|i=hc7R?;Icc9Z#g%TS2XB5m?&C1Q30i)e#f!Vm5F6nzfI*CUcfiN_<DIc~M99
c+%3>@{ODS0A{9K+kK<NT30{nZEj!l^47Wy3s3t;_Kp7l{P)yl{{X&Y+Kc}Hpw(T5PZQ72{Ca88C;ScMX8!=$YJ?Koaw`kN$)69}
9>2RE`V&`AcAp@Z-K!fwvx-d;!e9DezxefLM2sCu+soo#^>xka5czWX(M!HLE4|d=w7B0Fo#odhsKYcI=l6Z<c#v`0?X*%4^;P9w
HnsiJ+LQk0;a<<F!}ft*Q{xL$ZXfvmMy{#{9dpctaq0GwMIZbQv-K@c>=xhJ*JJ%7XYL{Y0NKCZr*4NoyczO8c|ZIA0Nt)vSGkJw
Q2Tw*{oH+P>3KPil;#&o5nGS#?NjHwfBbPO#k|qlTFv4;Q}=#n`kJk!$Nj4h+pf8Qy>tF5@c`HF(%v|~(9bX@_v=#=I_~yw5a0d3
Q;P^jEubIzGNOh{onr6HwTt}{1NZ*`zV%}3Nz@0CqT2re$K}`h{{Z@AwSM_diEI6XrGLlASAY5AR#{rkBdOezG(KgWr|^HzS!=oe
%({TcF55EvzGwS2Tf)8{g2L7fQbGR!Ua)`DU-{`#_=8>#6!zAi>p#{z)-sv5v$>6^T*-fP<<0*99_d<IU5(YjNn{!S0G1FZ_x}L<
8oj1?dcwlNFZHkaY5V^GBlw=Ro^uRh{%`pByZed%06dnLFh-e?eRXT4{{W)@0IYQT?^P|HJ4n9Yb^fwXxS!mr32P>&Ai48L+4uhd
-`A;SvioGG?Q)N?r~1z?`2PUernU(c=AX;8k5%%#$u9o@<JCX*YFjI5VEyR-07$!@tWS4qZhy3O5BXv8TEdkSH#n2d)DPeP09pS4
#MYuUA%;Qbf6qVTfA7_wCrr>IgId2Hef*#C<qQ7+2m4j3{{UdnG|%mwLNA~GSlZVY8{hb+RQpzW{{WVg{{V8bAeze7{{Y1Lo;^nU
sXxD6=8vYyt=*=NrT*-v{C!=2&$54Yf7+~V8p0dEbge#bve<vi)$jhxUWKP>*4k`oqWCZD$!`bGb*MkwxBmcZb!SzbRB4@7nQf!^
3e_z%`%U_s=l2o+0CRWoHD-9L;v8BPg!UR-zJ8`Z*T3HRtAOzb#7j$PWU=tRp>unGb^ib#TBM)rf8CG$nu|}hw$UwPzVR6I?%(}I
sIG5k{KsduC$ZD-r}H(Pf6U)M+=uTy!+*0?)y|Enr}mDW9oDD+04}y)c_M%BNnNjnVb{E4sQF$IvHM-``irev>;63S#XsHt^VQjO
uK|1?i~Se=DxVg={C!<d{-V;Kv_$(eH$bx1Z0_&8M}2qZUzGm<OVnol+!p@;?5%S;KBbL%>%^DC`$qHrU3~ulyZ-=PD({FN#TwnD
dWVW`t+ah1{{ViL-^DNeG~3mi{hG6;_-9X+(R@>@T8m8&fBH4F{{ZXtKli`c{{Uu@p{wAp1Zo~D)IZ@e@n!yCxc>l;Uq9vZzuIs5
WnQPHYr3AVph@9Bh4wy1kn?8uQ$H-X(*FRSmC^VQ;NGd@%OChlJ|lU$Cx=WwxzT^s%QPR}lm2<Fbv_P*`%_f@$M`FwN2c0X{{YM6
>Hdpj{{T%S{{Wtn`Xbi_ddFP~Ca;CGJsaRwj|GOAr5$g^y5IVXNI%z~{v`+Zt7pQ03t_(TNA{nOG2#t>{ywjNiq_NqdBVTdt5tk6
FT<@ad+jD)?frXJonU+0srKDm&i??yy`zYKcD6J>5-q-;9fgIB#iPIcgf%<pJj;JS{#t(VG9>oxUR_FutwxdD+-ni(g&KLc&vE{y
**<Azf9|T(_PQ>qs(E+*E)jn3=e5!xlXO=90PRTM^4b3Y@zGFtUdu<1{w5lBq5Y+IKl=ON`=y)z0FAHvD_j0VQTDDQw6dpX`c&U>
IsN0+?K7DY{92he{mu24h=1j;{y$m}-1C`7`nrQDM&<pUW!8MzfA8HT#N+)}_bLc=0z{ITf871u52{+p{;DZI-=IXW3(qUc6LhJq
ki3}}ai4E4vTrr3YYSN}?yjS?w~yzNd7V`&m$dkSsp^pne+F1Zac3v|#O}98Z~p*n{{W6}_zxANW6WmJ++XVU8e}u-7xz}sSx5f>
Eg$8sR&Nz+J|e;J-k<%QVgCR@OVrxZ{{Yv#U0eO*#bn2$#F~KCb(tj9br1RPb^f9+`sWwiU-!QCQEwk^GoKCr0L0kA{=VzX{{Tg|
{{XI&bgPU+bQ*M4J{6XG^&h{J{ywz}r`<f?@Gs&20CZOi;-88-?})CS!=DSZzqe`+_w@<?0M%MA@kv-B$5Z%)efFWP32Y<#`j408
!T#;6Kl0Q5x|*9?@m`PNSpNXw67U}v_fzG^`o{Br>8JOk{#Cyya}}e5{t$gv?7ATT0EDaJF0!A#y`TPFV*W2P{&~bJsgL^y;pUC~
sjS`oyHURX0FSG`FZcJ;{{YW8`|b2v<n46}4++ISi=bM6Y<R0t{r&9TXUP}+d`tW>{{XXB^gj+=!Fc+|im(3BdWnRc{{YomL_YT4
?$aozbE0aVBEOGb)gg-1!TbANFZfgaslUA?Sk(2~Cy(uVp0#hK*jlD9br+NW03qA|0C~TaaC*nbNPJhVf5Id1lSPxn7aup;t|R^2
3I70HCH@ulsyc7NzY%;`)jr9uYxcUdwja2f^)3GZ;#sDDvuh9hw14)g`x85o-uSNP<5JpqPrzpPM(~Y@`LBGB^sC?cWeWTEdh|~Y
{6GH7g#0`3kNOAvx76lO`FDx`0O#Ug`DrQb6<N2jvG`RQcuT>j?Kg*NT;8AFU0Q$f$Mj0={3T`f?HBC2E#LNTp7U?Ho6Oy)-OK*~
O~2=#^Q1FlNry%7jf{R0@RpzUp&D@nANn$9{{R}r*R8zqJYFQ$;{O0d+a{rP{{Sw!c7NrZKi-|{&b{JG4+ujihderBiut*n{{Yr~
pMTx=l5_kk_|}Jp{2490c9%Nspm(&B&w|<C%=<j2{#(r7^3rqv0FHL7O-AT`8vfgg)?HUm`woc*{DbsY{^#(`Kl@+A6Sq^%bz3uc
llMM+)T=j>{<b3ifA{JMyx8ubml1h${rZ8G=fX?o!-|b0iaCFE7SFeQ=%4M1yL}rS_#eSs_NlLF;y*ImRk2Aee|V4|nd>*Xp|9sf
abWTP0Ib;i>0V(ZamD_}$z1K1ilMmQE{mn#UGGo%;kW+)9%``;p|4+THntX4pU3<8_kZXVfZB~b%TFu*UOc_^R&ilr40m^TUuVnz
0Ic6leJ4}YG4}re5P5&~<@=xhy-|WaFGv3XL6*SJaR>apf2@`N0N_oUu@|H96qoz|0I_ttoAlrQzh{#Y{{X<Amg`Kvyp{;AwO_Kv
e}c>JKmD|7vu$<u$$Yz6yvXE(e$VbyTItm6Ev;|tKY1O#;``}{cAaZ$r~c~GPy0Nd^V$AsfA6N|r+$BR{{THc<J4&WSJ;L>*QWRX
0AiV_T}7naPpWDcQNd>i&SaDBr3I7fdZng`YbK$8KbIY(f4u(yKi;Z(6_xef{{Z&(y%&*i>HdLh{{TKvfAMepUzIW#Znb?v*HqVR
Jd1mG^R&w+?f(ExrvCtI`>EUOTka(jNiX{qERD#5V~_dg{<5Ft;?VsY{{TUzM{Ao;GrlTG6A^yv`<`F?4XQ;cTqK@s`Cd==Y8SfY
?R>74VgCSe5VRlbBiUIxkBBTHl`SJbYP|kCTO{)({{Uy%f8bOKGAyN})|MY+icO#Gr{1nVTJbfcT8H*7muqvZYLTb<i(mO={{UT|
?nnOs0<AmS9cNne;?{K!?5jyWceAp8-pl_0T_yhj*;0)n%GXb|o*gd2+S1+rNZ^h?{CoYTrj1dN{{RT|x}0!d>(c$I?mwQ^%l=($
KltPS0JPtLt-&02*4}QRF2ab@&i?@1$M{s~2#&cw7g`S$>mTrjTMzULUn*^B{{X)i-j37$+J6`OAMaL!EBG!+HGdQ8zAnH20GEp!
I5hPBG_x$vAN&da`TqcVyZvJ7(#pzf!~Xy*;b}kbm1eGUN<(vhu1rsmhf#vp{{6zg{8eK7T=AWTgP<D|=3Q!f!>yK`We57%ncM#W
9bfjUNGJ_TD=SY8=q4}iEBi}dwxyT+_Pu|Ze9!Kpd7IhmC&YGgX!?9I>bHMyztnGh`|GbS@A)6S^5g#irbFdbTJCf|34g*nrd(>e
guZ^Ys-Hhpy8i&$G5-K|B>SO%8s_yTI>*F)H^YCyr)l49y8i%Y%$Mc=0KUAnrcmzy>9bqvy5h_G%bzmV(f<JJsE^H){{SDFpENS~
y69@K#s2^jjVgciU;28wPrX0;iT794w;I6EbwT3@Ztbit<buxcP`sa1z5f7K%)Wp8dt3hiwXuJA{fE7J0*Irwj@H`K%eR3xBys)C
i}zP;DH3y9)}^Rf=o*%x{;%xzvXuV-eEh3PWoh<13tc`hlkD)UfA`AO9}`_mCH|eG{{XA|UDw*5{n&qb{Pxtoe56xCWu5VV%UbhG
2ma9Uh4zgf`n!wScmDvo(kn^-0FK9AlP<5LK*9-b{{VPT+>hpe{C2!|;o|s;{{U3+M~yr=YZP`DdX3J_LhJ6u6n}fmU*d0;wWk{q
DIL|viZpE#S=TkaTJIix*VwJ0Pu@#6kiYWHSD(JkQd?<y&x@pv{{Y1{pJLNK{5miE_5T2B>A#EqxqftfGw?2#;r$lhTDkKswY%Z=
sqU`6XHPTd+aLFS_wd(YGI@2JjRq5#yt5WjKZ3cB55Jb${-OT>EdKztXa4}cAyr@fmb$?-MF9S_z@zy-0G#Ldnyl0R0OZZvFaCnm
Mch^{cy`byhO9s5qrvC@0N>A_{{UvHdKda#{;_^y`}e<P{{X)Vss8|>Zmyx^w6L;!v;P1d)-d^>@Ceuc0I{r(2x;=!=oW(P{_<%4
)j$1pnYXw8g;W+Q>!urRF8=TSdD_e6{{Y`L4V|x*YXzZ;{ah+P@!HbyRjg9zrV}sxea#i8=OX_AN|C-vvs%EDo4m4yPx)p40BtLe
)*;XCzvrj=y7W8r?OcYl`@j0<R*rcddozP0#rG@E{9UK{j0f)j0E)dsT7oGz%4>qw?SFUX%l*c!smtCus~;<B`kqVacC!Bf*LlCc
{>^jl1^v(2KjqF3_5T3;O;NtO^1sn-e8-cw`)^X;UjG1OTYZ8r-d)dMYJ6Egh<rgU&-_a*hy1ho{{Yyj^vejedk?qE7W?`C0M!2g
u~mE};pnwJS8tp9iyz<K&0P+ys@Q3^k?O?n{{WvTf9I^Vjms+si^CdU1JBp>U-f_V$$#3az7_EQ0Nd`QlIZ!C@IUXL{(dF?>eM<O
i>i2wRJdE4zx0X!0OTV-dsP1bo@-nFDDgeEgJPOqjTQj?&8!Lk0HHN!ByCP3yhGw0lYO4s{yrrC0KOthk3!OI2l{>Y&m4bp5Bci<
0Q^m1>2^R#i}|FUdEe*$E%nx3>IEYG?ql*3{#pM32mLZym_*Q@&+~5Q)pcL=f}e3e+parT*01$zpR&dBLH__PCr|waf7+<^4MOVg
th+q_0QC@mv0A<u(QR!lzqK__lFrkQ_ob~2%?ND1&up0Ttu4ZNY5xFBQ~v;pHJLQgNp&5Cpz`hQ{{ZKw{)I_(s9oxJU)nh5%>MvI
gZ}_#s<TIH{{SAJYvcZ2r2hcfR-nvu#w&}j?F@gT$Nr=L0E(?m7TUtnDLhH4pWXie%LISodYi-E5|>o}0EzyvKEtFz_Y?kl)_;tA
U1NVQ*mT4Gj|a$y{{V@g3Oeqsb+2D}_kSb__dnQL?0g5|{{Z+&p>>n}2SL-n<LYnu>;BDV_*=j~+EKrVyk+Lt=<uffpT#Owj}d%B
I*y(+%X?4kZ2}MV7OD58{{VWEM%3bJ_@~ES9JTWFzYbdYc4^YNwZ7N9ZRO}1R6^FkcK-n5l}k+1zqjQ}{ZRdfOiJuD&3;?!xI8cL
`@?>H$K1#M%~8q9Zh|{43*q&KViDbHL-_vyxm|C=kA(WC#A$!wBJmg6Y_wDR=enEk-TwgBKlW=&M)+sopN6|UN%4nSI)=43`kgWl
-hAKP+gpDTd{L-gXffLBmY?v9X{7%EqUmct@8$mhuA6@E`?ZXvV_I~@@u$Uq4)}h@{uS@TO+G)f+W!EqxrhByf55+qtIYK85Z>Qv
fponW`$q0R^$;ieh`;HypWdu1Yh6#oZ;_|}0B2~M{!jVqEqgD4d@D8nd>P=svsmFb-s%tk050)=d;A4Qz-jTErkkb(*T1xURsR4L
ABf-mO_%z`R{sFmabHOMJormv;bZ>*3p3+>p=~~)2hV4x{{YLbp1<z@029`4gFHX*`{7OcN_6w$FBe^Z$E+XgCI0}fl7Du)T|eRW
z404alUewMt!GWKf8Ij`{{Xs&{+X}$oBgWeuUPA$MAXu3yhZWwdB$6v1Hn+fa*zI%spJ0uMWuSRy|#tmZ7$P6(Db8e8hn<vHor8o
{{X;$iND%44vR0^Y!giIZjEhardp?w{h=g(aewKG^^vPrP10?22=28_KO%jNJoi^$ym@y20JZ!-?yY$BDjvN$W;{L=y76|s{iouY
c35e@xQ9!D{{ZFS{{XD>r2Z~Hg=?>lz}f7NOPX5<BmV%F3Abfo=`DYy>GlHu080CGj|bYP@?ZGm`J3fxmQNMv1N~HYHnM-u3$4+=
{ykVo=!8wvqv=-%Gilb|XZO-SE&l-Tq{T;R;r&<sS!?&uZ2thCt+y-x0FQI}(pug}Czs_)U;eq(ne{;*IIQIpV!Pe=qEFp@lSrC0
{{W`#3xDIwie#QH(yT3Ws9N6Ge}B)kW?%dGxfLz7%xM(zNhZqYF1{pKPj~%|;k$3`okRXx#~h!yi~hPv_bPcvk=9uFqd~p4d2IEY
DSnSwm%kCb{q`OW)BgaqZsUEE-FcgA?f(GYllZ^g70hZnCXIS0)jlEJX*Uu70ME6weod->yxnA~cABq-?`?d)0cf|k1Na^ZB(|`N
{{V{r0D#us#15L*!y{CdJMS54pW8Pd^XvC)E&l-PoPWjs^V6?<cVKl7?9UF{ORnBW@)Wf@V2l2`OZOJIonkq3y+6(I*N>&TAHk=?
Z{?%6{c}&=Nm0qJ{6c#V?E4!HBf}O0?gRe-AC3O(EAmJD>s~};Z1{s*lHbc7G}JC`r+@hM@cxnffA!i=zx<Y{NpE+k#RQ%z`!%(M
f9f<FAC}f1`sx1wJsPt#ulSa4xlI#NpUnRNU2-Jz<$w2@xc>kZd|dFoh0u!cPQ{vj^T^-(+mHI`{{T$tjE=L!9xK1T(!SYisDESl
cGK_Qe-+35Gq+#;nyYwP-rfsW*PKVATe^S8?B9AAzv+(e<3GnOc=hka#qoZr1>LTUH9sT%Jgsh|@^tHe?zj6*S{K%E>lbN%<2_RM
#TTE!rddCiXBYe5?AE-5-0vp%)8HQokL+It>6g0xq(0<!r~X?10MluIy;QtkVXA9ZuxsBOb)T@<5A{A3(kE#A-2VX2X*#u8@MVU#
smtW}BTLaz<NkY0e{paB0DRWoo$ze<t684wUGdG%s%(GcDX95=U9G46FpvAve=1`#Z6vYrJYVpF_+Lx1@Xv=ob>~~@XZPWM+I9QV
f3sej;hD|6R=x=EWVYHCk)-^Ww?D;g{_ppt{#9GSehtudi%Il<4ch+zX6W{>`|H?0*53aB*FUd!uT${ng8VP0MI2V1AF;HK58cK*
zw`4}H7gZkGeJHE@SI=S`X#hM{{W50?<bXy-e!}lHFEwm@!hSqsr`@e`o{Ely6^A#FnqB@e~M-3&FNi^yQy8ze{tb|hcQ_;ss8{k
xBf@&G}ZqA*`@Sa+VIDKw0{KYat$g!J5sv;0FTW=Z}s;L{9pdfKzl>aJRNJScvk!EJ}uF)sR<wKS2IukhZg?;`fL9HJ=?p#;a%<Q
-ZJ|Sn-#8;2m5ArldtJr6WN=Hj91Y{={Mg>=QSS(-|05KXM}Z6u>Szll*7!ofA|kr{{Y}MiG0Y4)jUu<i(8#*@BPmr$9Mib#+Gdw
Ym4-?J}A|n{+WXuKl%+r7mei7A%@q*+6<a&r`((UWvhSNPvQJ)a?V)9Qe7V`NsZ|;eBUi(R;3txJ)=$gtEi;D{{XJ{QaAOfwCx_+
&emx(s|#y?G4h^TRGZ<9ys(*RmcCSb?P9v}_x=9>#*3G88hC!ktp5P5^6f7De}Z4)U-%Vm+Sx^<$M)|x{{S4SUt+bq)9-CArQrVn
sr)|cQ()Bp0JZEPwv_(>q+0Du-}W6p#(|m^YaR8>8i2W$9s9S(S&yd6Z}zMETd4fV2FU*ai*lB&4=e2k>gw03?fq&v;$-qXz*Fb)
-nA%QAtU=$&yy#UC)u!{C-G6JTHM}R!7u!?jsA50{wjEGG|M@D)Nifh``u?+=e6I7{ua>Y7ROf?)4G1**4X)vH~Y=eSN*DvQ#M)E
^*ujH^EFHRxZtyXr~d$D+x_oFsI<)^Q}GP3>)Q3F+2FPP{+*^t{{SqH@XtT}HS{0B^{#(Ky3+MKzwPa2YmIkPw14zlI~y4!wX**J
cm8@m{Wbins!eNCzn5i?gmr&0{{ZEr(noLq0HHNkAafgcgUs3c-SS4BX8M*t-dg_vuJb+X3ORgHaf9|<Hr7w~+JBSut1#)hh5fW6
RM+oc&-pf5#<uInzb2m`-iDjqTUqJiTf3;><E)ZaVrz105@$iuu5Q2Syx-{XZvOyy^55_gSFJRSGQi|mf2F7Vwww2k{{ZkNtpO+R
5;OdNB?ebHtL+n1*M>Yts(Apv&uylD<|kkFrTgvrRjX@T4Kl;*8dZdLgMRqqgXP`+_xHaVxFDM1S>p3bf47fHqVFy(FY*5XOe-?!
rLh(4@ZZb(sek34&;G?(wX^#lmyXF*e7KL=uHydym%o$D{^dii>so%7qaANmyZb$zq#2%1{Re9Q02WWm2YPWfAn}g7b)mxrj+bd2
)~Bey*>t;K@6Y||Kk1SWotyi$9*>~^0AgA}rwhNe&hj+Zm#_D(u3!CRjr~2g)g2<zST1h7Z{p$h8@a7~l!izB)|qGj06cepeE$H;
M*jeS)HCXu&bJ)bdS98PX^9Iz_KeZ~_Fww<kN*H?HAZSCU6#9bB)8gMhb=zctWT)kPU27X7K!F;-8cR7!hPdenkJcJedEtE>hJqT
PYkB}-9~Tuc)yeG#~=4n6y5Ur)AXB*e-8LBLeMlhEwtOcR@cvKo&NypcmDvbxs!L^Z~dCH{3GIBC;L9?ZwlB8sIKmt%bI`P#rAah
Bl)_?p1gm0th3NH9ctN`#FFep`|dtp{ClN%jh4T!c&f|AzB$w3xzemPS+bYE^4{Xs74jgC-}|cV{C|~Q__G{3#*<~?ySuqBwLcJC
t*G)*qqnrR{{WWq`G4+oV_i0-eWf#Kz7x@OTi3TYaDL(lHva&k+Wh|j_s{yeBN7?V=$c3N9))9~TIqJseS+2~KY2g*SMPN7sbK!z
{{WuaY=8C7b5h>PuiSq2Eh}Pw(|JGmn$6c_)ik{>eOvohH2XSdWDtKB@chm1P-t^{o84dQ+OD;Kt$mW-*KVB*kVdQbetCZPzsvss
0jl=UjZ}Z2T3+g3^xpb*j^Fxj{{VoB+R{8RVWHThGXDPXe)@Um{pasw`K0^a^`xmcmCW4Lka8X@vuy*zm%6RZ*PnJEXe^+E_jdmP
Xp`lQe7>#!00JhfXf`nDKL@nG4O)Kf^;>wYWB&lIw=#b7^xaT+!6nsvN9Fmy=pGccpHYAMYjxx@$NvC)Ggm`l9_#%NNzcilX=`;q
$^QT?WRGM&r<m2Dk=8_!C9#Y9pX&br+!bE-K^$Ibs;KfubH!@M96hTT$DGvXE_F+&>~5vIi)WDpvVY$zS(cny_*X{z@y7?-Xa4}U
as0pd{FSlem-758sdN7TE)u8b^8Wzr)l*L6TfdSo`G&&=oS*Ln-zWZrwNV2<#NbP(ri&EcKC3iVKlaOZ>A&&Ct?3R)KDn%vy8hGg
Z1ThYuS0{#{{Xi0?PmV~zGMFY(5p`8?Ot!04N@05k*nJMqg2wOhF`ho-#UF4V*avHdC-Y}dfOzdt6gi))^#0c%Kh4Hvi|_TKkGLC
0Kn<Dz9G?n)=4mr{r>>n)$$n1pzjb(EOCD7xSc~&GJnfnzrkGwr*Rmy^KGt6$0z%HlDyZ%+LmT`t$%TG<^KTRb#&u%2};GiP3;~b
EF<@Ff52;v*6m_@SBkUK#iC2EvfTWU{{S6Nd3z8pJlrPA>x~{+9JM9Rd^tVW_64t-B){o%{{Z8aQ%|+kH7!ybYeOXZh1XB|VITLa
H6Xgax{R1j)c0TU?GN|s)AY>?{t+7jCcFOtiJjN{e$D;g`e$ETBjk&+L!#)q7xo2#*=KA203Wme0MAygQb@I55o(sF?7!)kAMy{i
{{WwOKj*b+8?WuZGS=EJ_?OyzpY``Y_kZ23+uPe;hPpe+HeX)Uy8i&vB>w>7Yo6xOiA%*d);|yQ7<3&zLnYMQ@BS%dKgQL@SVthb
L3N9(`RWOt<wyJ^n$Pd<?!VNfbWrC&u}q&oSG)P=fBEH1nHFT8Yft!>+8_9sPxt5l0G~zw0OG4BSJmMX{er`#r^){SU1k3O;+m@q
+o<B4L*_{%{{Y9-)uG^hG8i}b%URF%eW(0+BmV%)#Pwq}j*B*trTwc@{{WD_rSt6n0G~)d_^Qv;H9Jeg1+V<M+JC6E{{Z5u-OSpq
zc2Qs)z;5H`~Lvl{{UvV%}-j3?N4oC{;&J;e;qJ3Kj9;e-+7DvJ~nLs0Io~^&29J}!tq|(f5KbhiGItW*zxoK0L#?B?AAAeJSnAI
TK@pTS>iwW1=@e)!~XzwpRV|mQ1Sk%meG$U!pHtSZGP-l>p&KKTjRU$7vFt{O(F|J@<Reu-3w3A{2O8a00~aL<=tQZ0L!#L^wzUg
w9gJ%O{uBsap(U4703HA*CVOxx|Xwd_M&=!sf2$8NbYrhCHRA{c#|<*%jU=Cf5)^Rcm4%Z=-Mo|m!E36K76tL_kZ<P^)G~c6Jcp<
{k!8mL+qCS0P@D${#wgj?Y^6!-a%`vc%~UN-wuDwKS;4n)7`ygDx8MY>73QJlsrXs2A8Gk5_uo;-sq>x{{R76^gAo-zXIu>*ggl0
*j@hs%kA&py8i&azvZ23n~9ch?7s=<r^C=^_YgpyW~2WA+Uu;*JO^W-=+Ca}pJvl+?LK+uo91S3{h7bsu32IZh~dsF!@d&&U-(Kd
E{6XAzx|`A4>A7$?VNx6HA3lWs_Qa;V%kZpUVk0U)BLOc)RlVVYM&QwP1HZ}C-AnMKKuUwt-7wCMvF$$2iYt%tZDY2>U8U0y>Q?2
(&9>wXwHilJS*TUYYT7fy?a}>hyHu&ll{oQ>7BfP-mU!)z<0k8u5C0=0b1VZ`bDGfn^1W6{jdG4{{Ygu?+Sb-m&9LX@t4KPMWvzt
0FZx&;Qs)Yzuo=adnnVqLE<}8;mt9>u=Ld1z6&G&03Pvwz5V|H_G^l@bE=LU^9?h>y6?i>QcWkq8ZEbpB%MFfu5A-_<UjS(`?cvl
5AhF%wU79h>$+9$ojr&8jV^TC5`Vq_06iPly(_~W5B~s!XF>kY@U7R86n!AQK6jh`)RKMu#-FI@mwKdF*Ypc3`2PUujQ;?={{Voq
VgCSH^6FLQJqmRB2_d+$nlCClsL%T!FaCpE&%|*U@P?*M%)dB}50HAut6B4D+9sKPG^=k7Ygd29iKxK0YM=Jke*Xa0x!)9sS4;l@
l6B(E8h`ov(x>yF{{X&N)J7*qG3nMe@j!+kJM2&1e|E0H8eRVYt&F^BUK`;b80+3C^A3}LdvSTEKiO}8v?GEa-jDWv{cP&KF!-Jd
XdWH^0EAxmP@n!-L*_{;{{Yud`DaHW4{Umdp{D6_MgEJV+aLDP_PT%HHOcGVDe&ioCHn(-lKS^k{tY@Ct>5?4H{GnbJ|FyE)$M=c
qWF_zr$;~EveTgQ_x}LfZnY)1fpo6{+GGAG+bRD5=j!Xsl6imctkK9nYGhq%8pggO{@RyT)uWTHpQS+2!T$hlCgXK$L8SQdIKIiH
SZNv^xciaE2k%q=0A#BWFT}qRe(%EZTQq<3`*j4Cuz%y<d-AJi;jf9u?>uqwPWAr)ziXws+eQBXeSP}U#(d``sA;iya%a>$Nqlu1
&+bn@oh$zU*Ep85r14jX@9kr|ywoD_&5!pCo3H->_=xMi&^{h~Jc8@Y(mX$Ts@zHF@;3hf_oRBgt7)1xlw`CzH-_va`F=<s{?onx
0KR%H0qsvX&~@JnY4d%r!`}_{?QZk_f)`u2%l`mvpZ@@5tJ<H$PZsI${j%5LWwnkz<ob;N0L5LE`|Gxr$!lT~3&}s!Ppk$107w4-
whR9NvsO&nufyLCGvDj}As!~y<4-Z}r2ha&SikF>Yx}tBxlH-a176U+C;URw@#3Ev4LZYT{CjC>_Df&;X(XRKl?Q~r33zcY=fBjf
?r*-)v;7ut<NpArl7I0v*q;#VI=-L(011DHEq}1|NFV(O-+a>D%ltpMU!G58tGZ``JbUpn>lgA~_-DhnAM3V$=TyD_0Ir|&?-%<$
Xc^3ETDOG%0JUGj+9r>0tX@a*Vi*=hx7++N?c@Fj+PaSk{28!5eeaF!ZLMIR{$bWX^4tEtB>wOF0=);rehm11;9V+BKS0r}bX^+9
{ywIU?_Ep&)SYCj7n7Y(M=yvp`=7Dgf5(=DpYip3{{T%cKj(~J<k9U&<*|#W_+P_^OP~7|!}|ln7W~hB2g=u9^v>V^0E+ypQ%U%7
rE22d)@?rbN6{ny0FPZSdn;Xk(@T&3BlE7uOYr2&dHuKIjY8V);D5+I!XNnau>SzAfAi7*0NebkJyXQTNV<4&E~BbkeDFaB@Td2r
Z~12*`)08>PUar9;Vm=5@qfZeYp>sF*7m>g_51$-m&pGB>}#E~9wzvgeD)p(@g}XOczHkL_g0-3e823&TM6K;PvWJ})jUOhA<|Q)
*?-kP{c-;H{dPa_8tnWN3|bn=;M-`tyL~Hf*t!1zTWbFRb-%`rLR`8cw}!kEec_!e`xiy=8`?!5&%f-k$t<#edQbMNa&0$Wlc$K|
!he3nf5x`r<@#)<&-1_fx}Sj=-&2#C!^T&8Jgs|9NYnnDTju`&$Enj;_{Ixd3;iem00CzI0OG5wi6W1-#Qx<&t4VS#yt_!e=^fQS
-CCb#_KNn-`y7qUr;Bc{jklYi&GLV%@@Cur00ORd@4`Mcu)crn8=WUf&)@qHnn)i%-i^4f`t8JVNiW=!{ar(9^4mlE*}vPY4SA0{
);vM+XT#PWUaP0+H&*li0L#^^4JOa`q3cGE;-3-go@e%VjdU4jAAcHm?^FKS@2<~S^5eC&@}&La{`3C&YRkLuHiP0g{M}ngww6!%
?f$M^-}TXXtL8P0h@jE@Y&ib_gucs-yY^{c{gr3l_;Xpf^Yx$jO?7YFBKgo-!5n+mv^4(!4EUo>`&afii|%KE-{k($PqZ)n{QLEO
Ti+DuHZLXjhvU9a?`d;x{{YBugFyMreS1T;(>yW#sUE+t-SHmBd+)!W_h~hM0r+wY6}h^C=HfBsyS>(<BQD?K-OekB)xIKlYTg^~
4cJe4clP1uL-w!S!D}z^N9H%l{{R85`%UnzzlrR0yT1}@U)v+^{g2M_?Be-<=b!wv{{Vr~9^08V_BwvGb@p!qcxy<qu>Sy-+PwCj
Vt=*vc-#GF`~LuTy1g$%vheIM+Gv*Xi0Ap;=0$04Ki+DJGk0PAs!T^Q$K=~(KK*L!hTdCPu8;h9qW=KjduoXrwmX?;y0#?!YRm>(
PqNxcAK&AD_m-;K!R6ZH{(Idw{qwe)GyedkK{xu(B93q@#|X2F$(Aqm{{V85IV6uuPhISv?lnt$=Ee>s#G4kKbu^LLBy#=9=HE(0
u_W_+lji>b*E*|vrd;JOw5#!Ii245a%~z*~{YRBI-z!o~(Wsy8OBzQ5{{S6Dh~_!Fn_m=Z_b^3ms%f)Zylo!I;AQ^+$Caw1*?6B2
NBxy$=0N`d^3Ln!{{Y99t?C{p@cehkEE-GujsE~77E!d@Kku5SuIv6Nju+NG%cXdB!U%Ic)~WmHNBgly-~I(xV?`pR&E@`^7NdW!
T3J}xz?<a%08aTh{{Vp38>DN#C-{S@+IWLc@R$5cEWdfACDi_1uJ8H#oBnz~{PRWoooj2uz6!tbey091@!+|=u>Sy<Mv-+Nm-2tl
Ylw#)Vg3~U3iMS{mdWMEu?(9wechEm30(I$v*BM8+)Mqd;ybN2`c3};xrN}9$hZFhc0b~8_MbI@@jl~K(EKBRJ>QG-adbY#Wo-lt
AKES?`BpCH>+N2F;*C<%N3~5t@63PTwT2J%w-TSb9DnUKab6(Me%GjJf7>xdKBsr6ugM?Xw6}-%tsH;*Gk2y@mviv;!$Z)P)<ONT
uj)QVo%ZXe-M4?r-dglkMBR$*$kDtzrW57IX=kRx{m;1)FaH1&S(<<RP5e`LsCnPG(f<I^Q~ti6{b&8~pDk1Io}=ga@ng)h(ss{3
{XAZO%eA-t_qE&p15{a$q+1<pUB2-~p%?EU{{TgX5BcN2=G*@8PcJ_Et8+ty-}s|Zx-l6)vtWx(Pxqhqvw!V1s4T55bUh0ijofAI
En0i2{{ZK-zkYAlwY(Q)HJ*zAyE`u~w_e?U*IB-Q)9%s(ers>^Zzf;vSDk8bOMk4vqT_rTZ~ArD`)&UKEEoR(X0GF0)Zx+e%dJB0
U)@`$n19drkKGl=>Grq!eTSK-f5<}l{?&E<`~LtB`=~xqS&}BE{{V2+8_S!xExfHbf2LhY<XT7m+5RuUe8#NZ%jSOeU*JmSr=IHm
AMIE_cX56H01~|;{f++sdVly3`M=;baokce-qO+!1?!Hd%eK1<V+7yy?j-X3&-fYh9=fj%+ua>DO;-N^_jek!{{U)#_9FYSFZ>2Q
wV&fHD$`NZ{5#+%hwg8$VgvrXtv`Dw{>%RWeOFOE-`aB-Jetsgo$pR-O4<I=5^+@}5nI-M#mtst&Ohqtgh$Ln@gDXaGs5%TUH<^8
-v|DTU;ZYk=@(zw9vzca)&BtLuA_JU^ZxO__?qWFC2F?1rPqf%IrjcFEmM5_f6EACXOsT`Wm>D^PZmdWb!(uRExykV+w0yx<&uA^
kMV!~2Djxh=Q?i;Tix5~US!|9)GuAGucQ9}rmy@zfZD(C8iU1NA(uz6p6*$H<KO*Uf8TTWYni?A$xq(etapF)!RycbQ{$ah{_Z%T
)a|^BPv6Z1@P8lhtvJy!m1v#K?6-P0jpk@NrL(+g=Q>aRs#ZUH=B^J?_`hp;6WHrE2G&Uv$$$B3wdbB7@fX?Q^KEsD?Kgkl`z-r^
@*7th;vH`4;wa*qTCvr?kA2i0U;ac&>5d%6RgS-0@d(i2^K={OE&l-6`J-R^=cRJ`hmLhkK)knC_SgPj--G>Jzwj1X;598~75&ww
sdHoh09~KVi~a)D%<400mj3|hQxE%ZYWu6cjvU~vUPqzY`1X59e|vxD+q?e&sJ{OITNnHb`?b4c;>%~XoN4zx{{Vtdm;V4BuK~K%
u5JhVRI$na{{YKTTX?49Oqcx@PcAy?_6IMvI(-krww?mhB-J%G&a-r%zLWla)BbtKT+XF?eXm_6i(&qcB>w<C)Bga^ykGoTt)Cie
nufQ31*~?yW#s<=@#O|S>i+=GNj{XCMV*F;76sRsB>m;p)Bga=R{kdc0Cu~%k1{beZKBfr7o<n14=>C=@#P2p&0cYFc_y=e{lBdZ
=_lMz`Ro4x*wnh#w{_wfaMFLE!Pablt^WXb{hGhv%LuhiL+y9=zIs9ar9X#tNx01i!}_MNeI5PL@)I8?pB-4%e#>br{#3i;KkMK4
ovUZXx{cYF?6xxbl7Ag>?_+-yTn|1;=l#Ne?N9e=&QeQB&bKf2BtN*cgZKBd{{XT-hOgagU)pz3#}%jgC6Dgxt$&C8>c^gIYYSiO
3lH9Z%S+k6zSOSXL7(iif4=_!+)w^0wv0!yF0Xy|i040R=HLB%{{Zd(0M9t<D@V{{FpXnfxi+>5$NO_sH+NgCmhRwrFhX%<W;y==
fjx8cTu*l<`P{o!rdK+z5csBjeppUE$)?)>0LPV-KXpI*Duera+SV}?cD{SpI%ER1wEqAOYM0~95bT5fx{g8nLJO%iJzC`@zL$CE
r}$RAE8%B=HJ=gPZSdBO_Pd|s)Goi{&d2?)_L{T&FX62QJE(uQZsfZD<+ZQ+*?;Y$f2*&dG&?U8YnHHR7S_LF(i8q+)?c}`{{Xj%
KKzx*UbnM4@VI$YF;l@l2k`CD{{Tz>0ED+!kNtd;zxoBI`%Sm~XZxbMO$)+0hN*mfSFc_F0A*R9`F@c;{{a0nwSu&#eFwrmMxUkH
TWY%BZ!tg6?f(GXU*fKF#2z}<Mc#DDzSpP^_4=jX{JZ}E*A(d;dA{{?)8*wo3scp+9q_kC{?$5hvzqVyPM^Qb)O8Q~?I-Z9aJt3L
r{c+A*1jadC;tGTXNENY0GIb)-njn&W~1<L!e0}3qU-x=f3#Zp{{Zt8z4@h^{<*DtmxKNu=sps#yVV7++JqlH)~TvVOW-TssBqc`
gZ2Gp!~0jo=G#ZoEkD$!-HAWhjym*zhQ0uk#23(C+GrnP(;@qpSE>HD{+fT&O6hzV;c0w%{{R(FiZuTKvgsDDzf9BL`=9gPW&Z%#
E7Bypztk;DX_02ZB-!Wx0IPYw*^mDKimn><&bo95S?J%}cV|n`4=MiuAq{GO^}qGbAM?d}Cx`U?F3`uK=}~!pN6rL)`Z7=Unz`F4
wOumREiG+qQr<NG09KN1*;Z^dO;gFchx-?Nm*0QLyZPV$03EMBM|sfAs(F&h_FX^Bw}bD$_vs_Px_G|Tcjf-_Pu#$t!T$AT&#CKB
L*;+MGvr(U0CVlp)+dQPd;b6k<Wb$~IxKO&{IRx6wUSw1{gvv~F^OjN=DlsAS^;+)w^PseAy1oqa6TjPy@!L#-D(ErZGP|mJ#>va
NgHfm-ephgQ2mSIUy29zps@b{gmEs%-}BY4CjS7oe{vQ5YgBk@=Sqj{8g+$`pHltK_~dD)oBgS##dHvP3+b0$G1f$0I`IIqH{U<@
exGam{ipb3p1o(lzX`RC4^R6agEgz)4e9Z}Nv&YIXa4|!H_uv{Pk@htFY*1WpbPuIozdWuZz%`&Yqzqw@g?Q2*;mA|*+8Fj?7C{k
zxeU0Mlv~z&xYEjq5G|8;?IdL{{Yy6#u$I}Sg5p*h1!pXx9S$2Gfgx8p08{zE+_v0$H_I&*=d%(B)OhZuj<;jk^6_A?Ose@@Ewa;
^IUjuLzZ~$bc-9ON&e^h>1CJwoz=OIF_U{?de>Nw;swu%%pdaW{gwCs0N_v&Qd;T%01$5f0OQirNzmXQ^V-pFB~SZjn&@KI^$jmi
pIPw+qZ}6R{{S%iSUk9){<1xD_x}J9@BY^Ix;Ba@xPSQawEqB}U-Z&u{u%^dz3@)AbN-d$?~0n8<)xy0=?X_=zxLB*a+jJGjX3)!
hVJ#dO+WryUiqF}_aF7ee}#YBYIMfyP>KQKOaB1vYl}zo-7)@$6u<S){#t*)s}sbZ6Lc>Pnd~jU;%lwR{{SvlvTob|09_lTbQWzz
;a>~enZ})_+S=McpT3&){Kn(>q><~E()BB^8){!*@MeSO=oW+iK3zPUJBfeiq@UhT_IuS23HVD~_=-Q_BlwShaSw$&@AO?3*X3<b
{<?p${OjCoH0yY+V6Zlp`d*P~AN+Yh{#rv2{wW%u3>_!ooUz@fh$Qg@x{k5@7uQz5ySM)UrgpJ^%Rl$4b5PX(0JBK&xAslUm-m12
=?C9``e`G7593Ryc=9Xp_I(Rc`z4wAKearMF|I%9oveTI(ZAd1D(;=(Mz^)utVu4FVL$KZwfk3@d3XNR<<I`el?InFv|DTae(UVI
f7x#DEFWjvc6pk1nEwF9<gfg^PyXL(?Bj#Oo(a?LH4Q@V0#Eq*)Gws{{m1*?;42L^Pwh|mko-Nh&76HNf7IAT{{UR}^E3YdyI9W-
rZu1Jy%$xF#ahL``up8e{ylWh`{(7|=s7in_AJ-eyi0R`Vf~?Z=IDB4{{ZprC;Y^3f9u{a`DdT+y<gEh4;<jGvuosOl6>b&59WQL
{{X#tFIk)YkGW3Mw0j)_^ZP?si&4JTq)dNmPqt_O0JdZPS*>5S@sEc7OGve=Uo-xBx$^%2^kz3ymATR1+stEx+or@r{{W8v0KjV}
TDO?_8upbIZuIB-iT?mE5Puwh`!M&dPqmpp(W1DI%-Q$R_f|%)shvL8?6$DV_W*tRJ`xgU%r|jg*vEZqFZw*6yhr}>f3-wX{__%H
{{XpOU#;F>_)}Ph)+_Kd%~pS({+;f>+Wzcve>&+dHOpDzOAD=2>?yy?^Qt6YA=&+@Z6f<g`9Fj6s-oid2$~}=nLK|y&s?0k<%iqS
F@3%ZU%AK2yZhC%rd?Y{6w`lez+-ds`Od%lHB6)@Pn4bW<skBekN&aU{^cL?>HDAFZ>~6a>p-{rY*xD1y8i%k_s{<Tj@3&a9BUKU
J+_VEtC=o0{{XJK{{Tjd`n_c0ZmFF_cDA$g6koin2J+iPwg*tYwt#%a%<^rnTThPu@AoomF+n7M>!H)5{qOz!m;5UBpQmUs%OtUB
{&m5B_4mKNm!J3l0HsN@*swM0>$tz-o6%&R41dS%*ZMuL{yp=z;ZuLYHg!1Mc&AvCRdh~lq5aLW{{X;xxBLj!x7xnhDYcjVS|`s?
+WEH{#qaL6T0!?ez2?=#!_<#o)3lM{*mSd|S(v|f2a)8iIs4VhMc{7+*lRK9+U|u9kv+40n)U$D?`8fL^2qtCxx7hkwR<m4fA6Yh
v835*5?<QOJowBT2>$?UcIw#8Kd^E-XND{+;=Q`G)HPdp<Np9tviYRx{pEbs*U`2A0JQ%A$nmKB@W(dCvbS!(!%3ydb)#(X=D#<X
ll=C#zw_{?{#nWX*!^pE>R<E;BtPpn?Ee6P&~8wNM%Sdb!0}JqoBn~({{W3T<4xD29BVpn{kE}h{gtZf`QB}<tiSL--fgMox{_}u
JmbyYiT?ny)DmPpzl$FDpEE`M@-D~nCjS89sV37rTPHI3lTMFg{{YJ!JO2QSdb+Q3E$xt&Zc=}pKi#VrS6);g`CrFT%m~L#3sks^
{VT=Vl<~W&Y=_H(r~9KdVs8p)32^gW*^95A<oi_3H~xfiS8d~kF$m|&kALS}?bnOHwY6C^4+%s4rGIb#03TC7{CU}b*J(eA{{ZQd
b5;hwiM&Ol_)@~uTru;mzj0+@YMZCJm;12BKm9_v6wvjZYU&+-#~xSqhW`Ngm*}v+nFW{oP5%Hrr~d$JqIRyEMDW~NIek{<?p<S7
pX8fUy8HWo=bA4_Q~j0vYVE8a>0fV`{<*<X%n>h198t!R`B~XnI@Y~wquR!9{NFME0Mx?*ZkFM{x~u+iRki(USHJ$n(1+W#Kb72l
*e!qBnZJkGe(|WSG{~$jzSSkvnvSPG`s=6u@AqS0`DUN&uj5i_6>>W(DOXVb-qt*~yxHa2!ynBRtVjF5?VsXrz*jfoEo1v1#86$B
eD|=@=ba$_{PW1MMIZbN`B!@WRC<4#7y8QbsBUd0_<^tZyH)x0zYqBqR^P?u-|hbZR;&C?`_4Vusv*p7*++ljEgI87wJ}}mdV{c!
{kw<x=b69hns@xGI`YO5s#@qavdcY(hyMW5uBZP1pN&RO`RVw4{{Z*yv@Wl1yf>%M;+<C0&(`$~wzk$O^KIY$s?mS+DI5Ljg31r<
`%!5uzi7A;dDk=l0MBcu`J`{p<sQ_HOpR(dbqnn~K|k{MH`=bh>((Eczwfu&mDVKlOEJ%S<UBr--d}1u&zt+X-|SYe{{T!OZ~dN4
)vK=R*Lp;7TG&Gr`km~aO{#x)`_s4mGf%vKDsm{ZsQ&=O`(BRJeEMdGBF{JdJYIjxIR60MkMAFSwJxUlGI2|%Ll&8($7yLVnX~72
f4?lJ=8{(b0BE0@xnCA*w|0JAt$_3IF8)Xp_<!1F{{Uov^{ESEp4V<A)i3`5vZIsaPoDSx0A-Ky@9kIgiKf;y{{XdT_Zm8R7Qfy5
RG;gA?}Yh3;8lmHUY#FL`!%G#W!%zv5P#Ff)Bga=M*jfNzKc)0y_-nV?R+nyU4N!t{^H(${Cau+04m-z%-oGF21#|lh!5gHFZw->
oh7Z8`>!|6C;Sh~Z^FAfo3FHBMGbk@li~|Y3AKrQoLl{=bm%sJ&nsxvKc4ENuK4#$F-C2CLH1cIZd0F_=&v<tV;{bk%ktmns@MAY
jxQ=JsO!mZekR2SpZ%e#*xirsyqjy!JYVrv!9U_*6p??xA9wzPTT`Ja8C0!ft=4>VVL!wja{m6$&$G}p<+V?;{IdD;eDX>E0FJ8H
A*p!k*52BCsjUR}m)|?=e=b;;_*e3;7#=hh_cvGGPm%VgY2;1+0PBCctywzP#oNE1{v}?2{kK~0r-eNEV$Qo?@q)(_=UKRdNdDqa
Z~p+bVy;ea9%}|C@~_3mne)l#$@4$_3$1Zlhr}C8>7N*n{g1s|?bnGlS#5vT+sXd?72Qt^a#X~gfqU@|{yuO20Qlu+LE}Mr=l=j_
>b_s`?0=X3173eU=BGdJN7?H-7QHbTaUYrQ9d#@`5zQ<_ndmoK)W7oeX&2A^$v1!FwT~s>)8l`#-`vMpM_z{BFDCxe_n-96q|S}0
pWbR8WvcdO68DOac`e8MeUJ5(2)UNupY@fYHI|Gb&Yv&vefrORBT$q5Ro?#q!nDwX(sVBm3!k@KYWlC27vI*k5B;=<`qv}kZxBbW
e(Jz|lSn`K_R5pSo+kd-AJ{r)`Ywg1^9cU{pO^mtp3O<&-wr{oT1l;IIgd!R`5}ity}FnEnt>5%nlzf6P~J@xkZB)sAMZ-v-CFcJ
+o=2#q*`d!5l1G!cAq7${QIx`^qQ+asUCrE2ETU=wEBnqdg+>Cf2z0t0Bil~<S%8^B${QpyZ-=*h4K4VqkBL6vWxux01X{NTNN+w
{?Go2X*Zes&-B}``Ry<FR=LZaYCs=2^Xa;txAv@B*?#WQ-{gdMZ}!@={{Yl~*LvQaGnm@ZW0lVWSCh3GzOQR+e49cTe{p{0X8!<d
J++~-usGlTwqEU2;)ouDeODm^rWZFP+}+Afd!Dq#Kl04SR;{frZvOz)kzS4AKZZK}>sqyrl<_^+NoE`8m;Sl0@c#h4PEzD5G3Pi<
6Ggq$FN6?U8@W5ehyMUVuVL_q!hK`J_i6U5U);z13H!S{MgIV<mF#{O_#@%p1L=R-em&GJ?Z^E3r}6&)z1^#GOYsi3;>kvf;C(9F
MAB`4<{>;Ex`ivu#AE*e=h^8|!GAHCqkJ>?XYlv_CK{>pujBs!mh=Ars{a7CasL1nUDX(yIWF~E`20Dff6v_i0K4;3{+Y$rN{DJU
gIoT`_+?>p;~y1|_1c`@>MXzZoPX|$($c;g_<qmCA8z=Ce{=Bz#s2_*`y$u<MVI|_{s`-fpPS-68*=<7HYC<OZ4~w%0MUQ4v;<9)
YI7%(EWh6U^Zx*=j<>!Zd@$3lB(%S@wUbqf({9duyH@`IX}{V2b?91mhOhisKec>le$Ajj`z*AZZ{6G6H~U}n(Ff~ZhNj0twfkP9
_G?)G0OgIUf8(mEzxoYhQn{r%1UB9sw$rUoh&)xRe(fOhB$Mu}KkltthSt{bL9h6}A0omJ`2=Xc^Vj~H%^&`Pm6fRKcUKot-|O~&
YP^H@ntqG@*8UkL{{U<K@0BXY_NlPCO+xBe?(aVSqkaDXEUnZ2dBgtz#a9jIBeU7^o#Z-w-m`5cwW}E+C+CLC{(9s7em4IA=rwA~
#P+6Vmi&Kb7(P$m{Hy-}0j>*L_^Un5gojTC2+!Z2?xxXRZR4+rm;NXFEv}!7O+6onlji$HPqXGLogU$?_`YpI)amvT`4D-__T54L
SfPvfm0FuO#d)<H>3$ZvHntYOJ=N^;ZT-;xEzS2<zGv5dCN0H;8Yzb6>&X8Ak6kXy`~LvmnW}icAy``2dA=&s{@p+Pu+eQ~{nqdL
X|}cY1p8y(bq|TR+Q;wo99=~p?tiprkNqG1*suJw{{Vp1-w8pgY4ZO7ZEF(C9pwK2JeOLGf9X!Y-Hm!%t$9y|d~4zZKl~<|uAQXm
){rLjH&g!V-~PGQbNphu*X~|uujP^lfB5=;m;U|k=k%-kxn9{HO;6*QwGBRdT|QX!sQ&=x>g)TT?9(Lpi=b)d3vDXz`%6>1{mc=k
{)}e+=&ze?d~p)$4}U28bdmo6%X_KWqW=KCYdZ7eW!!`NR>SP@TwFhs{iBcdQGe6CbiIL`>mNq{0K#Xb_-g8VU$@-dYI?8w=^y5v
Y=6%<{{V$OE2O->vDI|5b>oZgvf07@rpYe6xWC@Glm1$NyI&YT#f$waTkEX?Pb&WJ@7+J|E+75oZ}oM1L-Dunq}6;_FLf+@{{U*b
9$l<o?5eq~y@8CYA6V<Z7qrV;Z?O0>)B8_QyZz0mgL1|H0DV_6qIjQ3@NKo#^p{_5*5(-0bsxQN7yUDb{{V?v`S$nYg|rrv-5GXi
`#iLsdHl4O{gwVbze?dXKa1D;^uOugL1DA^AM(Tg`C8Z58T(kDPD}ehYdW@|`e%i0W4DG*nvC)JmtXC9Yxfqhd_(b;KM&Y_gG{?N
?>_I}N&b;_aNq2&@i+cEUp5bky8G!~R+cTaJu~io&ob)bqVUIvtaLm70JlSB_N&jDf8YGi{tH*^1KS?;r0Sm$yk%+rldoLp8Yj*6
sjk0wD@FWUzvrEL55tcK=r;rHwt9T8p`ZBm$NJq_zr81aE7R7z0^i~em2oT=-ZUFDg#G^j_F?<lgunFD{+a&(vs?FHv@eM@iN3+3
>0j7-Y4-mBN}4b3{{YiJ_p2#UAGSWK)O=fSrysJ%cy9GVpYjfa{$11kui%Y-wa>o2cj8N^{@o?9C+G8@<<qVI0N_7<>A&&H`IG(^
7N@8~ccpk+M7h>(=i9Q={#?A@?@a#yeoy!nXkK{6{{T-vYWRoZi)rWo0H95f`Jes+S$h)s&!|)4KZWcGkHe82X8!>GT3<=FHQoOJ
T{<fN0I?l5PZ#KtOZKmc8vK`6fAZ_3r^|2u0Djk*Kj3xp{lAT`z=HnoUekOzrVsTn&jQJH{?6EXEo<ohFR;??r<YHb`ug&Jo_pKh
-b()f{7U}-yHV`TE`32|;yqVX{{T<%EvNP#ng0MTT1Awfy}SPauFSu6f7n{s)Aho1UohHPX}0n1{lp(~AO6a|WwH3JbtGB3lgR%3
`~F1#0Cj6hZyQ?PTEnGUUqqH^wcq_K%Xxp^`qomWZFA_0Uma;OTTiG-s73z6yq|uiUl3^){vSzoqh}qp^Zx*^x{r4M0QYO=j}ZKE
wbU;BvVPHLWB&jywo%9Pf4tPl{9|pX8(aNS<}d9C{&a>pzj0;%0L3*&urHkYhwUB$)8mqBSS^3FCp#0!-5Y=7wai{$=-PjsE!F;|
W99wH-%{PZzu8u=o^QT1T^sa@!^L*mmB-Jr1cUzoW?Iv`@s*9#U)sJTzWY1u^5e2c^E}u80CtaJQavkKyoyT<4~Tk~nSCC~Ab%~l
r~UI>y_TncE&l-aFN!`S-rB+c04`7e06`6(!~V>b$3KYl`_J^Nt4!(t0Kq%_v07G7jxR6uO)Q4f?tDR?^)p$1<>F!YT0f`vsrxdn
drh?3HmBwv?VH&okMI8grL#8L>GaPIct+nxpZ+DH`~F&ewn@CrpYRs1ktO)O<BclmEp<&OL8wXp054Dbz4-k<;5F{v3Gv32;yoYj
T3F(A^6sr?+`lmU-!Jgeohd}Feq*Z_y3Uil8(;PR0P+u>#XPj~zv;5ouM7Ck`*z#@KDJ(csjY9I{{Ws+kMXWf^IW=*%l_KBk`MXm
{nY;It$F3gjl9iEU9q<R0G0yVQU3sMYDlZPv*a~CjnKS79mbzycjm|T%ek5a{`U?40NB@Kr`>9k=Klcfk-=vJ`H%hSTD*h9H#U>_
mmg&E?DTCv5Px^=Q~v<<tFX}gORq(zy|vY)w3vO6{`3C;9<F+n!1Q}-n62gWf90f!{{VioRyUh_SHILQqr{Kbw6)FYvwvnw{{R!4
xgY*p&GIkbKi#KCtyo@Nd7>{ONk8SM@NKMa$mKeH9`ZJpd#jj$kv{3DG}~`GQ+v0U<R5?iwm){E)BHhUb1a`=kIaq-SpL%K@=E^z
!}(RTy!#D^$@3?lckioTvS#nlO-oC*)rZ-d9q~GBKj+%8wD-EvA&$dYy7TQIf85^x0Jr_wKlrNCwSaj^FZ#bf{aSw=GIQodA(#F=
?jOr^tofO=MAeuN^#1@i@6?Ys*)3Dem;1G!duuM4vRx`Kw^)DAmj3{nFZQ8t{gSi%N#Z>M-qIVrTUCk+Z&^Rq?*8u2zfL1ZK_$_X
%a{In)lF~28b^oxv#Q_ua!>xE6i+gFpZl@KytQ(VulSS1a_2>~mq4)oJKNazPb&Wa(-=R8{pb9u?ua})ZRgFULT0~{Z=ZX0C!KXS
{j_iW1YlMBGWi6$wDBK{zjdvBr$Eww=gJBH0Mjm){+mj?MxX2_KK0URiK6H_TpC`NX%(fo{oHUt_XTE)pEfTvR$TrelK%iuOAiZJ
e`#JpxjgT?XK()iT_yhj*;6e@e5Xrwcx)n`YpcH^-aqw{Kg(2-YySWdM25r6)3lHI@Aqf8{{XIP-|E->zrE>IEqpx}+LG&D)jzf`
<NKaudu^@%0PCDz`!UI`s@FFX=2^0avnF2d#d{kY4IfYYC4^o?asB@Q?=$}Zd7G;@`&FF=JkK}&T1i?iBg6T__qCaEso3Z?GvDf$
aoSnI^UpiU@<N~OQhxC!SC0H!AA@``HQX}({$u3Xf7es|U+$;gHOG7~&}D;0u+}w+e|dH0Y7is;0Lw2w?@uT9rGNZzR!+Nm-YU1B
$2z8;a~-6S{fonTeE$G1`tOtNb4UI6{uKTMt&L7ubvciPt-eh&PJv_9CjS6qZ_8}I@BaW7qE?PPp&0wcwblOswJ-kwx5xZ?LAnhi
{{U)S{{X=L>ibq#h;_@mYfrM;P5zmvzu2vR-+#R)`~f#LGsN1hgsJvehmj&D+)tO~uPlSc*^=vDzL)+bcCr1I%6I<n{I-++2LAvk
{{VKV*!5ejS4!~amXUeBU6rCN5P!5kg?9e{c-1{3{^~P6v#JmD`@fTC{Q5w@>frwXd-$2Vn)6F96GyFIr-?75m&>u;_A4*><GcP_
$^QUNasL2(RgFu>x>Rv_v0X*~09`+ZwDx2=ho#>5+e^~y9`jJY;C})8&fnc%_L{jVjMn?_uJ8QI%fI0M8+gCxlK%i-_N&ird~ItV
pRH>?ZKsj`r6+@Gf4%<zT`SMLWASPoUsL|dvD5?G+<(W^kZ%6~RsG+_wx@+TWr#gS-^LafH}_io_B^<ETIv4)?tjZk{{Y~Bbbql}
T4%&t4MOhs#Fs-qCzECS{{Z=SPrTpoGhR{R4~QE5=4^ERCQQ%rf2-TEYl`t+vn9Q+*>5!Hqmu9V5H|iRx}FT=tBs6LXdW`U)AXx&
ZG2R1H}0NvoNoQ>jlIA0D&ssy@f%w5oXd4(kKq3RJFCZryQ%*GsfKAIxBlb&)yrS&H#ZW$*#Q3lfyZ66@J9_y!1OI=$C~)_`2PTa
C;tFtUTdlNru*$r`>*{9sa)R6C!a0UK7X10$@cj__swJKn&iLp>E-_bbN7|qMu#cEQy1+A>V6=;zm`H`mP>d)>78dyFuApPKeDfX
asL2J>dmg9_J7}bG5MeL-m|q$N=wOkyO#1#_CM8EPbtssN>}q=$bM+P%UO;jJ*2H>(=|!>x|hg~p%6p%q>d@1yUkIZNg4kDYj-({
+*XV>lKDPw`nu4&K41K^{pBsSo%P51t63!f0Iq4emF^@>vf4Pjsega|-9O8V%6mclbSH=J;{O1Tzbe!Ix>nzYJ{s#9^uN6OO_ito
_IN)12FT`JH2C?onv&K#^#1@=YjXAL7Jm<XC8BwsYrOky#Gd~E`zq4S;Rt2_0FPY&N&f(UE1TLxzhxuLbT12PzAe=w(&3Ar`EC8%
c&oSZ4c)GZJQ_ZOsCm~GAG!0-{JMX$ANzE=?DpCZhs}?K!L!gj{{SQH{{Zs!tIPaePyI5iH5M9Wgm?Eij^F-RApZcCtyeM#H5u$Y
ITB5BzJ1)^>LC8-`R`m#sjS>zxrJ^^#ly><JlFN7c!N;>)xHudmz4eg0Pe5Spt`$)*3@bC8Rz|czus?eYTlhY9MxxcWK#3CR7}OX
(o@k39iPPAD{~QHiR3(Vt$i;`d#Ma%fOq*4x?cl)H1QXUW=OQHI^p93_t!7}svq;|UsL=)_&KBeKGM#$eKozH{yj%g+vooP+c^IK
hPkU^V@&I#gq1_jz8m}yp2ET%YsDr#D$xDNXa4|?kNfvtmj{Whd_I4%z8vTq^+`YF=6~K?fA+e$sd$S*v$cIj{{UK#!}>vmzj;6J
HEl!wxTpNFQ~B4N+WbcGW$c4S_<f`Q0Kz?QKW(3BzqtPZYyIl;B~n$7PBi0B;W|s-42>>JeS6}Mi2lzP-}@ihyvb$%0IqSZT+?r*
@r;mK>c-<j@ajMME|+Yd>6)7V0JXQ)t#}Leeb;qaf8itefvQ~FpTDwy-(5@p0LJUrG+R3_2i?hOr0H?}g5&*V%ly;-0JXYC{u<_=
EKaI)<ssf5_<yMX0AoRC{hx2)9THBOR-OL<AC3P2U8ny5;woJ~Ow!H7npcLcBC+uNAMy2b2j04u{(0`|-tSl%w}@`F%j>;A!&;=a
nj(M4)ziQ3rT+k?cK!aXT(5|}E!}zF@Q!$L)0jVT=UV>pQ~lcH<~n(KPf+nEjr7eH{ySKQ+O8l^^jj!D<(K<S{na1dtatHel{4y)
%O0()2>$?gb^ib?EWg>eU*`4YgIDmcmA6>&FZx`c^5Y)w{EaX1f4f<_pNlLn2iam9Efeqg5^etg&}ySj=AO{?DZFuErPw{BH}Oxa
zu$fT0Cr#b=_7yawZ-b5FNWG*vi|^TT;E(t{m=PrUURPa_rltAG1yw^@nC<;c|U@=__eKdtw;PLb^^q|-_$RDR{sFDYh4k;m{i2X
^qp(Qwwe$8O?*lsc|YZat~Y<=I_0mtb*gxp=k5B0zhSWc3n)L<{{X<Nk%2{&U%b=gx}E<3<?4AFN39zzK*1OKCXN1)_deA>%N2G<
4sgp6DIHY)CN|vIAMDX5@%`!L{{Z4@gm)UOf9Y0|eV6{b{{XG7VePd!?!MLMOXh#m58$e|eit8V`+lph%P0F2&$_hsF(d0IM?Z;R
k~z%RB72Ye@8%vq+32-i9~lE5{Ca<+f6qsKwah)$t-aI#0A*?SGk@1O_N`+<0JypHX0;MYAN;WM{#w6aXZ4wPJG-wLYIpdx{?*wZ
{P0T6k5X7V41d>uoBseEtp5P9_>VtowbS(5Uo-e18-MZUtQ*_At4SmKT-UGWRsCKhO0zn+JYlFo`>3?<_#B@z(=T=J5#Rpq>gV?n
{m(txO`q@{m5zzO{ZzhR`}FxOCbx^tx*zEO0N?x7N|a(_?WSl?tLPa>wGCEHM&jT8SSQ^|t9#<_-lvsoB%40w{{Y~uvEmIb((CLR
e8x@x0Q1fY$<*%U^FMX_$tn9JA6hyIyho@$%zo`Edv6rjS=xP)(p#KK{{SrGu42{=e)3rDJez4h*xy&=wY<{qk}X3@x)OiW2=`Tc
BxUuf9evijb!}{)WxB@y0Pab;TD_)gvgnqETlq0>{{UZqfBM%i0I;{U^JUdPv7`K|){m<ANn`R`S+>`u_q4;*N|B{JQRp!IOa9Qb
{?D+xj@IAqc^Y&cU;aevQ(DiU_-oI)lIGgZ;(xz&b$#}U>zBRLF6GkkY2fn@{kD()072iH#X66NEwvA|%i;YZ((wNP9n?)H{yUsk
Kh@5UtsVRxCh+CF-)htE<kW9Jzd!GGf4lwKv;P1K2wZt$+ex{DVt*X|Vt>6{ZLf~Ba9{o;wpV}k<!j{EG`=E%<nnaA15vgA0Dez0
vi2<6IG;1rlj4ZDhEMHXMo8rU0AdZ>=##~AYyN(qbeogpf6IHPNPq8@>t1A@CGjSob@p9SIODgI{#$+4{{RY}%IiU&Q2zjluZcA)
A3yy>@;~mV`l(-AJtEu0y7r$GaYv|WG4K8f#^(P3$9bkt;vIO2CDv^(ukHT&O>1wuB(6F*t?V@a04CPrJx25Xd-;n}+jx^pxc%RW
HBCz2?7L_CGJMfD{qsk#H2TTk*?e7&4>H3=jx!wp0PC-3MPDoZ)vX;P#=acTqyGSkS5S*p*605KpWV$b{0IBB=eKuW2Js!<V(|U1
hwbD40H444c>e%^{{ZnddrY<P)uy2W$FAO3Km4(pdnUQCf9qND7aH<Ck4f=2+T%-46#oEgU&;J>d9jno{{X&FeAQwf8S5S#x&F)k
%f8cei@%Zwx{v-n^Y>T%-%9gqFC1T6-2IncvD9rOwELGjUEIr$_O`b*(GL~)TU)jJ2B>xUE+>!ok=+@a&5Qnebgo&`JEK_be0$-!
d}ZN@^y?eEU)uiwq}spT{pkK0&G>EOEq6*bnzplT<VUH0qj~=T!EbdB$>rUBf4x!oKgLm6+CG_e9<6tIrv1<KSv=RZ{{WV9*F)hg
N+Erzcyi}P)P=p()9N~Q`ycvfzJBVD?w8Jb7yKj#Ua+2DClX2fhk{S}V*dc=rFmYhBw9u0p?{ep^X>06@B3tuBQO4f)!TT24J*R4
{injmQM8JA{JE^B)1+&8f9sodkNH=hc&EjBR-vRrVRfczHZn<b_Sf_6Tl=+=HF7?Z(RCQKwI=@3=Mxis<bS|_aTRr%O^w!{H1{)I
f2g%z-g%#PQ}Z=&+7FF>9NgZu+&(Lc;(Lf-Kfm4o06gl$_@_#^*OO1R*5Z#y`}eOO{IzfS=ezmWB}f``9pY-<Bc50y)8)4P{{Y{6
+P|UC{h_K){h=J5Ad<)T8~*GGDgOYLf9+zqulP(nJF0V{_?F5`i9d4$lgYJL`^{bEksh0(X>r<EK+hCu_woL<zVkQy3c2bU{6|4;
eKeYc78mhH3P=0@0QVGq+H@M7uAy@`*>1ecdso^1{c~pSJ1rV{wXIU#-tSWV^!{M~096<8!}(QfFBxdCkrsibYC7fK&yd>Mvc>-Z
0+sNUiBXBv{{U!fH+NEh<DOseC0NyUtsBGkragOBio?(Qh)(Gx{{VG<`&Toh+5AP<hns(OZQ<Kb?pXfzfBX9UFXdZ$CWE7Ra#z1w
KR)m7e`s9E=TH9te;fY*WvYohx7ed|t$34P{oaph{fBA)06&_HAHUoG08HTiANU<*4-M$i%|4-MJndct-~Fj_{&mOrepR*NKN09U
F^<-KLLqSf0DeF9mlFQ~+cnGAo%o|!*KIsKs$FP4AClHNk-yTlAC_PHXA1oP0G=zRCir?j)}n#uK0Wx~ZKB;zV|R7u>X3g0sQ&=R
sviM-f70)@MAGauo0#=E{{V4o8@j4oG5-K-_-p1HxWK)+xxbcK=aJ-j-|v0uv*Ce%dE#9c`z*`n$$JNof8bQl(|^^hG;n<K_^osF
15MKPO@1#o#X7H<AN>RDzjtn*_0hikpP;UqAG2CR_Dc(2E;#=Hx$>o8XnKrNxr#}4PoMQ~^1W(f_j#^)Nc`?p`DV>zyo%l=^G#T?
zx~tsUnOIV$q(;;@8xA{ej|%ZnhOg7_N%%70M**3-~Rx4zvrBP?V65L3Y6?@O{i&l9i;bqh18y2{r>>-(VkQMF|Stt0Cu<^5Q#ip
tbb?g_)85r)_dJM_z}P5j1qr(R{PEU#rLgSnROi_%e%S1w!YWyzvI{bcv(gN04+BE0Mjx3_T|qN#_OIUwa_g-!KeQKrOkBh<U#)c
EpMkkdPzU_X6z~Qk;qB$2gLJ#YUr9Cg=y#Nlg`(F?7<Xk{=QH8W{lsDN~3kJTKICq`zuen-an3a`JP!%`pH}Uqg<_x)VBJDv8>%)
eXmoy@~mF#_<wivG;sd_(;!=IaXv5crKg81KGmp79sdA;$MZA4_f>1Bmzct&xkr3K_>FZOvRF(0k8ynieE$IR#t-6e$L@;bFT7kX
&7ssSZY}NYf8)zf@;yK0yr0o)DtpVT8E4nLUw>pTCzH>$vYvnV_x|t7zv~%mpTF_<jPBy|Y%C-DJQ4o@%QV`r{{Ve+UG(s$4NO7O
T==U+Pd@4|5L`id{{TEwa;<a!0PvY>SHHd0EiQb&zMpm;pLg$8G&k11SK7Q&sK}mY&*k|WYcE>yXMpc)f8*Cy)^0!Rr;}Zj=p1z`
oi4ND-|agewf_KWTS+JITK@p7mbv?_YR5#d!PF)5$L}QaBl(@b`qk%iYJX_DoLbroU+za7`?f_{rtVvAIFtSNuGrzvKBgq>A6B{4
H{adrqv!q)o6Y|K$7>bmzimwnvVER7Kkw~Fb*bO|l->DO(0{q}Jye6qll>@6KG9tfrgBQ8q-c1J^=pZI-?!aCXCM6ZllQfU2iop2
7L}yj-$?%e$3M$j7q1SWe5+k9PxjvpBmV&3RcUPHlG;DDo1gbS?)tMoeDnMJOYgOPmRN1P$o~N6gVgq39NjK8JE*Pg{{Zpo?X+JB
iO2kccgg%8{?%>4;49ntdAAaIf54x;r*TT0k2U_r&=dEz8hy^CaDTs0>Nc97{{WWu)<5i8!T$iWSFBq255)S$ryYf^k9+?BT;Q>9
{{U5X`Zw&q<1I?-{wF$Jww)jM?`Qu2+9~(HI+<3d9;H*l)Tz+<u`~t0DHoG-b^ic;HE-!(52cIuw_oUk{{SAZvh)wxzrtEgs#;&_
vfmHxA}kSCQKkGQ@Fto603iPW4ciYh{#(!c=Klc4tBR&!NbHVTQ25hD@LidjOI<6%_ZpSw`*3-S{{VegZ>D?$@ov2oe{YZbH~ok<
$6sAV;fN4<R<_3<_swqUngy-AU-Hhms%D-?bv(2AwLWC<&+Nr%r^=sc`!D@>pZDMT6?zmu26VKw%u&lf{dbdZ{yMeoDW%8Km&iV!
rEp6hR!4n26*%-fP<RhQ&@uK+8p=2S0H$z!^+Q(h)~l#R=UZu({$H2<%JrRIO+Ma8{{Yc`*KsHCK%1*F{qOv@{{Th%B5ZGxvHHW2
UdA!#esSG+hfmh7u6%dmLQSow`Yws3C-BBU^cAl>@eheL4RYzOZ!QVR`5_;6FQq%gTI_eiJwCu~v$o)W(?jZO3ckt|`m^I|PnqZ_
a;GcBCJhxetQQxT32kc|$uy^GD)m0qv5?r+$2|po5%4eecb8a=JXzzbSs}Cg_O@<5YmfK8*{vUgzXbd};d^B9-^8n{c*U>pp@QZ1
#TWf_{{U<Kn%MED#qE2>S9cmW!%aR@rvCuYL(B5~-}>kM)UFEErBmIecj4$q;;4FNq2mt)_yXDOE&j(n<)VC+P=4+xf9s=v4S43Q
@k7QwF}eF@m_(At_b+Gv0FPTw`uB(UoBg_>;a`S&zl(4G0JD}UHJJna`2PTpIDg)6;;*B8A@GC4z7jUKTBLF6y1%ddu($sJc0X$1
y*eKjtn?}KR`_&Bj`$<sM~r-9bakox%-#I+YZ{0C(_XD#O?YR*J{|Biv9-}HqqiCP?qBAfU-z1<-)k}0$C;&#50KyR3gGq6i8?lq
6rOF@?$WrcSN8iI(4p+k=UMSinWTTLk~rg!_m2MncVbtT_}|6f+Mnt7cRywD<R81t{{XxDYySW}mF4~^@$lF6IPb{w{?7jZxw6OZ
zuues)ynD`{noL6{h{KUueZzn$NvCT7yJf_Gzyh?oo=b)4QIq+GH%A5;l%k7KJNbj_iE%mEzop5KkT-;wY8`4e3E?C!d>{r*Zo|=
InVtt`D+JL@hr{ER?&$4Bl(;D`mW!r9Ca}#bK(ylTK@pZKEXcSBmV$#Jle(7*6QxnJkf2XNBzh@*4Hba5?}1Kj_lgU{>Sb=@22Zo
_P!hYL|^IJ&;9$YBSgjGIg2sRZ=@gim1*}^R}=pL%X$9*d9(ids{a7+kzd`*<xS#$^oc*^)f3Em8^d}9zgw9nlil}LzMXHV2)vy?
!~Xze{{XIVEPweDyCWE!{?KA-7g~S%tGk~w{k^p}{7rR#`1{oipY_k>*+s5_6_*!RUSy6w;%>Q>Kc#A?hion`ystM>g5UV$kvyIB
YCdBkds7{!*?+ZeXW9P%JYQ`?4Yr?e6q5av0sZ@@{{Z5vy0Y-!h4hQ~C5KOr-oyS|zn<IWZ}=T<UhCcix7chn3m239zuzro&*U#=
`=iP<TT45SKIl08=gHQuS=xP$>A|=2{{YzXH*Bu=SMgq(Z)^Vm6Kz{ggZq}S?T`NeuUU|I;?(~D$Q1eaAN1pE^8Wz9q-w5Wy_`-~
Tdxu766gCD$UpPn?4Do#g;@6ST#KjseT~Ss{{W`x{{W!ZU#R$wX+P4ntD7kQ0O_T}`HYoH{{Y5>%LKYC(a#_IY4_<7Q<u5KY71bJ
&n}JO&3wuK06pjb08v<x-CUbl=D(KaPoHF;-AeQgQ^Xq1t<1I&{{ZN<sz!V0<w;`DEN-Ju`Cy6ukN*Gy{`GWR=jHxWg1uO8Hbot%
Hy^+p`E|6qR*PX2km{DVx~<3XM`Z<fT8_EnJ$@95T^~h;(Ea}aBE~rX0Q3~ibXHn+h4v4!fo&WA0DcYIs(H)y9LJ8`TWA`DUQy5n
m;V4?)5#munkR=e{XSo{4;twoyZfKNuSnF7h4i?;(#`OX{+^GR{{ZkB#e!W1@+?MTIR5~i_FI3YFKB7XV%=z#Q~v;^iFAql&-#9-
?R+z<rT+k%r9*w?{{V8y)vIRKL2oCW8)%nN`uPi2r*)9L*M1fe<NjJ&`H}ws=oqNx7qfxOUU)KHQ~qNA0A>FF0NbPU{{XF0()=1k
uNAM1w2^WD06fRb{{W#^O$Cje<Ui=15L5m6@1&AX{Cc!>?+o~9zjF?i;Zt`10QC}$SN{MXrOq#78FV=NKZpJ^g8u;RUuhtZ`Dtq<
Yub2U#X5|RG@XB2ytw}WpFNAVy%R<FU?+>0{>`2~A^R4i@_&U`O)ugjU-P3_>nNYWeWCrDU;F<60@i-m-kuclG=?oc{yi(kUKa5n
m;H%6z5f9A&FievbT0(!+OOF(Uju7mO`j#L@9r1=1O4jsoi|Op@n8If{5gD{NBpzWuKfQ1{B{0%e4YVa6a6<#)wLKS{yjSO)s?^R
+?+T31n#W8v9HznPd~o+OQKuF=4w6_z0kku_J1*;Pxq>QKfo9N0B?d}Yo@=S@<BbV+ehZ(`?7zl-TwW1pM-TQX}{u6tKNU3&G#pQ
<IcC2{h1?go)-TAWY&%E!p{yts!69^{kGTbaAMkY`C@lZ`DG&g&Hn)1tiG~!eOf1(Y5p6Q1La@G{iI<309mJ9SjTC9Z~oW)H2(m3
E4T3GsNCqm?e%RB{$H(bll?N&{@DKj%SitK+OFS1v6oS_f-P#oJGtObCJU{f`0ICuOn(o4)t}=n68_%O4;Sb<57}-!H*~n4XZqVx
+h>pcq{VSm#GN$o=R0*{9iF@PS#={mkS%=eBKJOIwmW~;TQh&lNWbynR(wIFN2qvm#^%)j0H$bn%JKgI!2bY+f7l|uPS-%uo5VVG
q`C+Ee#0%--2VVSdv$U8zlCq?{3)(jT3Y`A$E3ey>-S<3Bgg*$eAZuBHufeA`moXE@VAedrTaU<EtaU6{{WX&Z}p$>2d_)fw8-@R
Q$W2lf23VcslWaAZNL8jWm?kGye(ln-{?QtetcFc{{VmZ66g48*Ms~gs(E($hlxLN9*t{uiT>jJi!b7pjH(*O0(hTNn(o)m`!S#U
H^{pAH-F1d;;wE_2y0$4@n)5(3v&g5gX}OQ$M41dwrPLeuS(JUBX@7%3ky#+TYHJDZDXH*-bF?GwQ3(W<51Og4KGjoea4*v=@!58
&3xbWlC+KdEB9+Yb4^SwZ$<EQwvsjGjb-Pb`Q!JUhx@fo%fbE~d%Im0)wT4KW+r&|d0UNl8V`fTov+*OVvhR$@8_CGApZczWB&lA
W3_HWWuy3V(tE!UYO&f+cK&4MN7~=rSmR#23dh@zkl}3p9Q+?o-FT|-Nhke0UG1y-f5T6LH!{d{SZAI;@4=|u?Ee7J@m(&EY;VVs
wmOv79qg=Ze82b<)4o6Nm90CyXJ0|(+goV5Km73dKG!e(^Bxkg_R}<{6EjWl29;_4mElc0QiJ}R+{Uy20O;Dfy8i%(>^!jkA<=HG
5B#|sR#|2L0KZ$SLi@wN+Lp*QtNmM6o=^Gvo5_KH?UGj3pQBr87QRiPjyHe#;To>b>qk2@<vH808~jD{e5+rC`n34}0G7`@3m5(K
zk4lGxYR85DIv7+mx{%yPx*(Ue`hcK{BB$GuST+1Cyr@xpR)e|<MeqNZQQ6Yt&IL>{Ihi2pZN7^W$i3r*y#F1A@B4HOFMY~0OzHk
R&V?H%l@^S;w>gEPT9|JYWAn#9}8dK{{Wz9g33?&a-FUJ0Q6bKXX~C7@fD4zu+h9}EE_-Nj-zWG@B9bM;r{?yagnVWmXbbE*FR?e
02a@yT@4rP(b``-Y~LsRd#U@?+IR!t9*f~06hq=U51uVkWvYMEU-|3)^?HPF<9lED`O$QpSN*#yrnZ;<{mcF|#qs8gXLB4^`d+nZ
C;d0mq-dA^1ep|%rK!YNx|BVR%GNqdtvbT;(m1Z|Ji#CR^;F;*)uC|>*V^Du`C~uJDu24){8eP!{6X-v9NO!4H+OIMEqu@3zx)NU
xAChnXnKaFb@uNSTp1((0H9r~{{W-^0NZIl<+uKUQOI~)<x%3__(<jZ2Z#L2AMf2>!R4?0vHt*`&Hn(7RoOnl;X7X@)){WD?&S3I
F0ZBk0BOIw>fI8nc$VVA!Y?XoU$?yf0J*ZVPx)-$`zrqcx7xYkV}IcTi(OaySH${?f5<!iWEQc1*H6C;L;K&yRuY*ep>rj;`(CU5
mw!9`$Uo)gQTJnq{+TEDzZ&FqJJY3`zYuDt?RuE`5102B{(0L&{?7jZ`|h=wwe2v^ed0YQ?RtgB?&rO+lgw3%`?1H?ILH40uDt73
@m;5j^-E0~!Wy-S`wZTF&CT!b;)&D!UzfZ6V{WRaPR2DVlWJO&x_ox}C9S90^-m*v!5{a}%_B2(jy(SW6?pce47!%Hb*gyJTJqqy
8#L`c%lDTLkNM}{%l`msy$8f1!G+$J{{RUu*))Cs0P#1}f91ZRFZ}S0zn&{H$3woHXTTm7@+{B%zTT&hlYifTJ6C-u@|+cY<IQ|i
=IMJH!%K?K&-<JI0C{x(0N4KcsxWDODNiEnSs!JzkN1(J@8#_O0DJwa^|$zcV7iC;e~59d$^QUA=se4azwM)a-_oe+J_zvMhjj(E
tKsY2XH%d3L>E)}(*FR!w{W%9^@yA`Dai5*&k<cuY4#rt*xc%%f6La--EaQ@Wt;C-UZe2a#y1w;W}s}X44*#2jXb~MUr$+hO)M>>
n!`)`Uak}Uf05+bTmJylIQM<;_p6z?@V32m<>()5xx3US{{WU2zq_}K{iz<br->$}8<_d#9|cF{c~?_?s_*`I85SS@y-@!Eglp{H
f14heY5xFB5(y@jzM?-2t-KqhNiF`XqS!_JcUMq(lGY8rgRS_E=vw%G+fqwT+L+V4pEv%v$NvDcxvf6DbA3SYNVE+DN|(yjn&Rr?
{#aXi4Y~gS-CniOpNF0!)S^$eXg}Ci{{ZsE5)bsJuXFIngLHon%RS6DhR))D+<xQzKUBE?0JfbY-Tl?B$4~J7{{Z=Q{>g$*zdQc&
_5T3)-D51o+BgH|tta6AruSn>{?-1<l27?`pYQ(wy(4s5?mQFwI@oG*Pk*fI^4;n7udzPM_bwawzu*<^x3*e6oImi3cz)L2-SsH^
%bC9Sm23Y1EhKH<^3eU!S69Ox4AU*6i$=7#(`5eumTzM_FaA6CKT5`VjE!S}iIt;#FYtbolWU+`4F3Snf8KxSRngk`YfXdxTqA-%
`R0hL{{W!XB%8#RpX&8nEARULgUkN_$cg?HJpLw@2>$@$bE0e?^y@m#ztGn#u@z<Zj)>vu_9jbv7&x|agZ_Euty^e<f8NV3%I7V7
bEVu#``Zml(m(odV&D5NYgQi_czyXgulxbgma+Ddk+-vqeiLRN57<X9oCf-{b8Ta3``pJ_FXJx@>9((Tf2~-hynpi1=UV2hyh?mW
d@t_xOD&)B>YjS8$iLd>?@&?M!w=fz{^WJ1ve*4oRfP|TG-&$kR$Tu8)7*dKP-=cX@V<*<KBs-HTOvS=@3ZFVLK`|Onc}sJ%^$n2
XZ{jv3;X-43k$D4NE7GT_f!3y)!^R|{{UziJbR^2rhGp8Z`khU`z#lzpS`<(;_}z~tNrTid=qo3cyq%LT0`Nh*{<aI?q2EQgM77e
!%8vckrA)YFL$BnNjb+_qpH2t#k2W8C*H1bYd$ic{Y*Mel^^^H<^KS}sOsNpyS5g(r-^T`{!gFo#-I4@K~s_WT|pS2u|4YDo|koa
aT<a3ue?48G~G7qRk~YCRU41-F~X?zC$)N~g*6We_#qLzIbr?3t-t)f&HK0_{{XIa&G>V|&!}C)rNLt*+_Hbm2vc*teFfk@*~?bc
JefR6n_Gwf0GM5``rrF(-}23CmaTOIu7(~{I2$cL#s2^iZlM0zHyY`;{{T^C0)L|0{{T<Uy>G)`3UxRw5BAf4WkLS{KE6bsz5f8N
l79_*HkIK$AHh}$X&v60KFFVQ%-WFu0J^{XG5M*@@dh*dzwEo~{{Z^tpC|r3#dx@kfBgGBsyHv^GHtbqyf<K$mNq&irk}I@MXle-
{IgYcKN@P*mcQBp&dDSH0G^+2R<1Y39xx*AZ#wHu(`5euo-ls;UVpvXynk7~5_$TDp>q@e0KWeK`U=)Gsrz%LPBf0!#9tQ1p}gAZ
GGqJxf9}8D^{+D4yiE+!{`Ofeu0QeEzum5W>rm7##$%Ucf9=%zeuXvP?{Ds7u($sE{pbGxcD))nNYgy}*uHOsjBCI0#@FPF{<>5i
V88zWTc~*n{{Vefm9~@M%XvT2^$Tgg>%DKmdEvC@M$lhYlm3~({*PTt-RN_B$0uiR;jj6B@hJZQwsx{s>=!;2)BgZ<W20W)+<j|q
9V^CqoS(hZE}*yn0Ap-%R{f2>yI_9Hpj%s7N&f&$AZZ`|`fSn8PbtSiZ>j1MaiHEnpY*~Cvp<LLtp5Oe{{RTx>)ZbT(@8#m`}Vcn
*`J6<pX{w-;!mt={{W#H)=dNAWYYEf2mP>FsdLA%rH?kyd>5|j5dEveT7TGM{^0%J{)Js#zkxhZf8;7Z@8tex{yLS@pMzf#{6Kuu
tZRq<;j0~Q+k6DL5kdXE@iyke{fRYIi~j&Yti7}f_Gckw@ax5LOXWiwTK@pI@~ugG@Xqs3AMrK#qi1RU#Gf-)O?&X;;Qoti_Dw^^
r(6F3rf}cgNZ<J7E|2h|;r_S(03!FozY#wF0Qqb#+8_N5s(!FPW8`tE;G*$n*He#G{{W`)TeNHc0FTv+9|c|5f6La1{{U_0W&Z%s
Yq`7lRib!a>N9tZ3(x-mmL~d3$^QWFn%A}X5#jxC$$Yk+BSW+PKXo76#Gm%ht5#m#J<Wcu`yMr^={i1?48QRp7m|O|5B-^|DtFR#
6aAeov8c)a08A{bq}%@he>zvuwtf}(N8!o7$)Nac{BNuIfAYe|a;N=t{_T1Xg}xSRelCX|Beyz5zx@OBtvREM{@O_Rr#xjePt__P
7ij(&@UEvX*)*>R-fFiW^Umw{Rn}>r3UqskeBTtua~;S0`DxRt#TWa{_xD%dwtoif^cz$bH@Z#KU)-NZU;UGs$bSGw_Luu7!!HSW
kN4+}Pa}W)1-Y(yW6h(0{$t~L{tI|k`(>_<b!!<P{+L|cRmb=n;(ap1?6#V{>;C}P4IQJevSavp;o<&>BiB4Jcm4Yt_WLXU0K3<1
RQ~{k8^_v3*ZL2{tNZ9b=hsoSj_3aXA}-gg{=Q$-;(UV-!98M6-Cv&;CO_q;_IJzw0FKo;KWE3&uAj@)RuB6A)2=($-1f8UP(}OC
4c&R4^V-(pIUxT48mHk&8teOaR2sR1&(`OG(bKPy9C1{CX;c@~xsQqm!2NRK*Nt;Sy8i&Ka)0q$(-Yu_k2JY|<KNGZ`~GBm6aM<I
xbI?lWyPzsiT>qhO?70P&3KdVsQ%P0I0&C6+k6Z0#h%SV)8SmVU-aI~Rkx4-03D}act6FF9NPF}#1@wy^xXWZ{{Vb$uc^<5yfi=3
<<P~w$M8L@?QH4)0DKWzkXucs+T%}}=ga>9o{w?4=>E|*`h-uIG;av_#Kr!fbKzwF0I#DXH~ss<*Fz_QbPKy*viPgQUJ|>v@;~F|
O%6zZ@7&!h-0x<*xIevrKk@sN`%^TB%7%PKpTYO58RjOxQa(}Dz5?qS0RI4llfjUUOHB3CuD{Z){{Y?F{<Hns>pUALiaex0@R;9y
kN$Yx=}RJiz^0F%`|7>@G{bK+mzsU7a2NagBURs7+J}a`&ofZbkJxYj0OzD1>ZShxu8Y(D1yS|>VwMo%li}W%;uwC_{hg-5{{ZYy
=G)wVy&n$0?=5R-`Z?0#{?FBI?!M0-@LwOc+W!FCIsX90x=ScDtJ%D*S5LNsRD<uQ`niAJUB7v2Le|p$&(FKH@dekHKm4(tHIY;L
)>6b8#}09qzYV-O;ybVOzYAMw(todqRMVu}^MBJtq5c=@w>mT#@qE8%h5qH#3wIaE_gQ*KwcXmCLO=NW`!(PDpS!6NV{g+$ll}oZ
)*o1A{>0+6%{RnwSms>=P1R)I`}wr%zb1e96jJf})OXsJpB1c@I<2;&rjPY|H7glBulx9!O76bf6d%1hRq}tiwZE-C(_hpCUuv}Q
-Shtd2L?a>Dwnh`*qE9Gnq}15Y`S&+n|VE?5~uFx-Tv)m%i)bu?#}Maj9hCsKfeC}rcrKRGGF`QYoxx@v<*^k_^3V@TV6>20LEv6
-Twgb&T0!E25MIF`JNorZ+tm#{{TEb)Ys|%0DQe3)UH!PEjMnVt4$TJm-e)Q5&r<(-CH&qA=G7q?a==Kp~3t8pLHd1_jiA?D+Ub@
;)l*<@z#@l{BU{tZ`nWcB4(`ldZZ@aEq~$OrKwzh%WJD$Rc~Vd0KQvk{{Vp0h`oJ%qW=KGNj$Rad&(!tWe(}S_wj8^(|ntw{(<2y
4c~vKT{Y9a_wHi({{Ys0@0Y7K-Z1b!l^2tC@@PUo`C)aZNeA@BYj}HH((YxSP|~&iHvZy&`Dp~}`>4O&qynakuYb$dwd8-XWohN2
f54mP{#3E}Q$Vx2{?OC(OBt^J0O!5yw2%J)eKu=!+1^DL-6Ma_^Wv(y2|wkpmmmG}SaShg&b6rZyV)Q25<ScR0FPFEm6g?n)7^h)
TTLXN^U*%%`@c16O^H8xWs*qas%Vn-w2DaN{{WtHeac1i8gN|QVLsJszx~N7;hTT_vi;>$wYrMj`CnkU{{VmGtF}{1CD-n)Ki{iG
$l8tn0MJr6x!6AE_nMjZuk=r~-4FGDaX-0HHPN^}Q9Cw${{Z%?vPWrmzW^kVeb3$h0O(bz%HmFw+S|n>zHE`tzj>^yx#FLBkNsZ%
0KWeKdW~<y8fJ&(+UgpFLh?`fc7i`L;&1n3UTdDcz41=1cPH7R{{V!3)A;9;Y?rdH`z!Y${{VqzgGzBTwe3ew(d3?OLhMKX06ftA
%>MxH#=NyrvOX!*ztVx1!}@3bPs{%R0qGCpmaU5&BSzBYl1NN~;!pLLPbZmh@BQYHx&Bpa%==0I0G^-o&Zg&IF^vw5p%LXxpxIBq
{e0I@Eb`0#^o`A9_=Ce<7Pq_m27#vBL8@GQ@Ij|tNe);3dN*Z`t@xkCR=QvM4Yatt{x?4|TmJySf90f}h`)_<aK<gg#r^%)*)8Y)
0FSRSf8N}G*VNy_zx2r~L_tE|!=5Al)caS4{C}xWC;E%sM)nBiw~HV0&L8hmT-^AJ!WIL{)HK~<d$<1pmX?$KviZN@IsX9S1#YC5
`p1|3pZ<$s{{TJbk8E3i>E7S?zutTbZP3xQd3>8+w9R>O{{U^Su0PM<wE5X5ocNKxBI+OMJ|yteM@&0^;$LH`ukU~BqkrtR%G_&u
{rq$2w%-mer@RyY0H%vyCUv)8;f-6Qduz76{@(HKy(WumDARNuDgOZCZ!{0)OD)In+be&2``(q)!ws&ME%aRi*X$a6AG~m%{8#sn
dfWJCFT{C9k>D6%x{m7Sz#6ujc?TB1WSv?lf7<!J^Va;DPmJ1by1m+ea(h^R^d)g!_-T{<D&|<=fj<0>HlkKF*Nb#(<MvbH3vD*T
_~$?I^?m;UTvzy0{jR2$wlCQnmF}bC-5xLO{{RU5Ec5Q>{{WW0ddKBA_oUtTzdEs^=^iK2;`>d{!*f0S{{Zpzb#<)6=FR?ntE7*_
!|b1B@V|rgE4y_60G8KZ=vMy#?{0tIN%>bbu3Y%XQu6e>t$)b4pZ;NbJR5#r?@c@X)T`$s*_i$=@xO@lD5J4$14NGgf07GRsePfp
@01lwLDT*yO<?2fwpuu!@9Gy)N%Q{zy9fUO6<uG3Gz}NQ{$!9^Z`9}i0FSLj{%K$RmEHGat9q8MB<)Mv3y|hKJ@EQnK4Gfs8vg+H
rl>#V>go?W%KreaYX1Nt{#7owrJJAh3%!3*yOMwP{$&1IqL21covZk!D+^gAnqT#G$Xa-(?K01GbU%3~`p+}}03D;=339~kY`(#!
MdfK$7S@sd%tswfdE!f54@SDbyB=f5wIPH4ekFgpwc@&;#(7}6p4U%`DI<gb079$_&l-5D=I{G{`D0J{^|g2TV*dbZ{p!D})scj&
(uwU_65Z+XUEk|kgm-$K^!|0!{{Z?7YyQd)maN`*uEx;$qWKeN@rSROH9sERTbH`kd{AKe&t5g+&x;o~m)~Wz)b1yPfBRqf^>)$A
rz4K0VNNI7I-kaE8aZUOu)nsR<NN;rd;b8fSrGW*8@WH$eXimE0NeR%<0$?seUe}K2Z{dx+^L}W%dW-7pQ6PN{kE>3?5UW4YEwS-
hsP~xWBbdf<Jgr(KaL&>({vg9Nv!Ku@!3JUou4x|_gDMPUj<(LUh$0ad0%P~<Jz#Vd`YQa%WEzCo@dzx5+C9J0KRJJ<v+}0Q#g;=
N7y<~j(_27c*p({PZa4tWzlr6pG?yHzv6%SX*c)3rF#aNd^`UDEwt@7{{R8jz75iTI{2SOi^`8jwVFSA>Y)9nHJf<<0DGWpANBW6
u30X|lrtK9zVklYmsjwem9N@X9VH-7o!nchrF{4CujBQHjBNh^;Rx_0*|*Z}Ch{+DVNdw_{{W^i{{XUU=I<4JUh%h%ztJ_VQ)Qt4
0GDV!Sij(3-mRa8+UJLKd;b8p+)E$Z)BZhi{{Sq%`zpG5XR!U`wKJ)i`%m4+OP^JIFwvvZY+=@QO+GtKPiO8R{{WvDKj)JF0JZB~
)$fXN`>3V;<#<wjR{h`ZrjPrQKbg9yU3^S7{%4geUSItEPyYZczuj8%s!^>{M}0cfX~g%3@nxo$7?)6&&$#{wA&+#g{{R86HMsHk
wfj$tyjy-FgZ)LWmujE!@BQC1`_k7UJ|<enYj^#fFWEHoPxP%`>-~Ml`!Lmi0c)1J_`UIk_KPI?4wRVEEoM%Q{{Ss6Is468Q^Iom
Mm2GK-wE?ihrA)Jc#iMv8WxWw+`fbV0A{ag@Newrso%p5-m|EElHd6M0J;AFeSa6>Ub*nM;T`ftBv!gKcDh_2>)v<TlF$Cu-}RO4
79S4{z2EkS{3Ta1Tx|aUQ}!6v3xE3Nzxy?HVslUBIPjTg+L6Y13*hp2cGt<#COS>LpMK;)w(4K^d$0S=`B!xhg}f)E!;P}z`2O8=
-#_bGkKp^ce|>eY>Qny!+rr2H0HD?fi1e=y*~j)<TTL>1kMGX}mknMmOhl@l)M!EmeyQUfD=(+`S4R6>pL6{N1>64se>zv2_=8rK
LiU~|)orwM{{TL)-T9Xv@FxBm)bU@6yf5LMJX&~zThy+`&-n5`=->GbYsa-sPsaZM5G_8*;J*WZW9bloubOSJq`&V-)zgQg?F_3{
jWP{?#u`xjRfmPN54C^OVIJ@NiC%4WX>|8rYSb>QW0U@UeE$G3{{Z_M?BwuW{yxdAc%;Yw08r~MoBseFPAhvt@JE9*`G0Yz;(zXZ
(@S2}9$E*LQ<|aXwq709HEDn1SEt<0f9Zq`C2v{$7x9hWW|j!xkN%=F{hC_$tqVrh<SA>TcxdU?`Tqc2b#)!T{yUu3<R1(yVwit#
d{Xe<nt$om!|f9P0N=?TkF6Q~T=EYOd_M6`fODs5UIz0&zWc5l{{SAYip#)X7<E7Si0COF{WJdnN3QzA!=JPLyua}^_>HXUw-A5N
8!03I0MIMB(;wj!$I8<DG2(4^{<~P+&;J0S3c{u|=%<7{g4^K-i^0M1H;4Yw{{TE8p622I0P)<{cj5m4gI^FNwf_J`((SB7pX;u*
8^6E)?0<f}KFS{+=tCY7_<8+}Xa4|CTC{P0<QVf^mYt{g-u~FiJZGfZ+<(s)^zS=w{0W}8>SHP$QNl#=xPNBNdr$~9KOB9R`~Lvh
R-gP`Zb|SPz?wW?>3<e{S||Siu#9kj<T$>1^r=1>c$9~_)jlBENgw?^$K=KT0Fc~NdM1-4q`qf^&WYkV;Qs)iZky#r{{RBHYUY+E
r*nU+Q#p?e{2K7B>|bRgS-X$^d+Ik=Kl&}2y4Ltr;Y|WB?FF;aY<!RTZr1VnU-<oWZ>4-p)~&zNwY?L<Qh(EmHT?eo_wlfcQOV&C
2I#i2>K-}N{{Z12yMy<U-D_{=MgIV7;_3QUUe-pw!UrK~@n^wWY`@sLevN;u&%em~R*$0Yvv&UguI+@a+iPzac(AzD8qdM{Z~LBo
{{a2<{;E2w;-8DQR(7A*z8~<$r{a6ee3mv=UQ8DM0NrN(?K;B4Q`fU~@mp5ZQ%L^+piYkrii!UKUk%nz_zh3AAG3)@)5Tv5^bJ${
8^AhE&y6+j`R#8H+7JD-x%-uF@4$XH_=_Tc!p-qElcVXs^aazeytjY$WRWY|{4HVO{WD8~9|>FOR+?SHVn4FLzDxfAy-{8!ml)63
ETjJbZ6I2YYvwB)--UcPq4-7^Gz}KpMX<9(`5>`By>IrtTm9<jyvUF4jDBTudL8U~mb0#FRv*0bH6QGM_Z9_T{R!l1=`D31F6uj3
VVBH(-}vv|tfkIv$~#1!U0>}{MgEIDjQ&LMzu!;pxBI0&VM(doSm`p_{jMmdlJ4p&S9kvaZnExmGhyQxElBb|wRE{-{{U;vwUdAT
fhBRj5%vE7vRYc|6A#_VtLgA>e|eUugRAlE+FWs6%5Jk97OyAC^8MfUYmZF^{{Tm@v3m`EL8w02r?tA>C9glj{rLX?I;rFPy+Y>J
*Gc>T0NXl@7C$Ha^4-2~{D&J=tF27lN@n|fa7KCA{9pIY05e<omHz+;?Y!4o_Maw|_E=?`f8Mp1XZ<w)0OG3)!u}_<*8CZvYxX0{
{@Aqs)c*j1%-&;H8~aB1nmrHT--@sZd+j=1I@kTVX8BkD0E(`Ez#bmH{{Vy+!g6RD_0E%UbW2a%{{XJDm*xH_U;hAP#cS;U0Cmhq
H@<sslw-B?Z|<&s&;7_gUG?P}*Ng78PmEq1@K1%bq2{KYKB+YRU!1m)Zt~Te{ja@F@n?-SPYL*T>i+=69v-%i-UR;ukdB=`@BD`U
06yyEz5sZX>-L)G#A}%?{{Xc7L3`xGjlO-oj2|pf{{Y`xnv`k#yu*~e<rC?Z)$I`ZLe@7Q$G$p(ZA5?DI^uufB$ng-b<vaf{{Yrh
Pp|&!KQ>C{<vPya`&K9-=xNdF5yuys<y%L;{(0A)&Ek7mEq~+dfA2rf-m5lR>`}y*Q4cfwo8+wJ9>pECuCHj4{jOVG{$Kb0?MnK*
T|C{D%<1}_uBZP1Ax{!p>9+p>^xx)x`)3;G`cv;-#yy{9*Z$WZ{czh-S*>+z9-$T`{pbAiAH<*hO$mK}Zx@xHwMYK|0gmJU0ElnW
s%iHhXp72<)9oMn9Z$I1{{YJ$E|ANX*RkGz$EDtX*!!~o0N*vK5BjRX{>wV&1|0bx^4ULj$^Pq8x9XZ_?xLDKN<Z#S{#?KJ@qhMV
R#~@GLo9Gb`>B6<T<O-O$NGMib7TJ7{_#KWq|IBgmK)Fc2VC1-{{X<&q`pI4CWv{G%l@)T(z5fU{nwlS09`AaGX0oz#b1X|ht0>G
B!49%Gj`woXsa{c{hlw~5BKXYOS+cgSv=p})t@uWpqWPH_%)I(e{hpOnf>$k{{Zi*sd3@G8(iNmx8bc4SqH2cZ~N<Lt2Rjwll!mr
asKY7wUf=4%7jo?DU3V`phf$wI!#)~{=9V=qyGTMSmLxl;S#*JiU@2xeXpmN{{TO!4e$Phpw_O`PxZG5pYT1kpL^oJ4QYS6yVmVT
{j~Ex^c>V(lVd*hJ|NrOBz78yhV@_i`n8hX{{Zi#Bz}~~li~%x`riv^lm7tMj<U=D0HMcH4;olBKk*>7)V0ay`-y96(XadpNkXMr
v)4RZam=0{({%6l?ymgr{B=LZtV6AQL8`!0?f(D|HKg?WEcVw6{{W#1hVSBTfu-}PXxjaRp0nx9uJrG)>YAO`?>tF;_CM}fK^?#T
MCI#eOSiSQ{ne$1m;V4wpZAi#{j}>$By+c48N5CRm205uGJm&qr%7!W{q(}1{{V#BPSv&zXW|Z-qrv|GK3a61TYtc%asL3I*QD;A
9(PSY`x&ZJ+AN>FySKOh0CCY<Wpr~G^Bks|b>KTbG);d<xBmN!wUSr=0JewcYQ6oZ;n&|RTK1de{{Yw2f8$mzWAN?NPbKz)r5OJJ
zde*?f0c3?wzKflOouvOhx7~QfBA3rNaD3t{{U)CeBba4)^jw8Zf$?Vr+=BRX)*bKJe%&L{{Z5vh19+%X?pm5AHv=sv9YxO0G8Uk
@_*=+{{Y$OI!A@BwLk4o5NTRO{$KAPp6b`^)^Ps-*BBS~lYTX+YoK^?ORu-u_!`?%lm1vwb!#1koL~0OtA12_rn;Qwm#=smLznED
CaV?e{m(jSKXv~Af4=_!*JWKzd%*VdM|E}L5w2<${{ZR|*2+nuxBmdHaH`|}1l-qA{g#eD(x<cX{{ZLLOSM>F{{X(e`%~_<oe#n`
o>jHAy}Qr;q8n8G{lkB<zkRC8INQ$|-RdTPvFIKthSCqeboy4;{{YAS?Q!z>&se{-`!9n07pq!X-#?N4sdctFZvO!5n>YT2UCyIv
f8xun{xkmoMX*0QX$F5!;<}N3_xqhI7Jm{)aee)vs2?KG{{W)t7D*q?<$rl&_x@F;hHNxQd{L%ow)Pq?g>;)6X!slTFEi#pd7EhY
n>}kb_Upxy%RZlLtyw0a{{TGn>t8Y}fBNYo@&5n;tM{{OI+*gM2TFtfc)<SvznA{HN&f&W{{Y<-`)}Ms_Df$b3xE0NSo0HODlY;<
dHdfP>)MZqE+qN(PX1l0f7>*zxYtM0BF>4WSx5f>T;NrxF0bOWwR@|nV}dyU0FC}su4Zjs>sKG>nv9xthy49){r$)NbN>LIYyRKf
^r#u7t$3Q~UH<@O>7T#U2m1d2GyO%E`%{0n=#@gqMPa}9vd?imo@Le3{{XGHZ}z{U^c71`)HGiXX?{<e6{VbRzxULQw{th~bNoiK
bzc%%>HU6rAMPSn{>;v$Lswbx1W-lh%`VNA#cCccxwy5SPdEJ@51zU2h<Ed8o?N~pzxxHj`QX#h{{VXV`@U!QYsx%n@rpe%+CL4(
4EGxrN$hODd9y#>lc)R!yYTo4R6N{9HZ=O3UH6Qy^~pZfX$Q!k$NV+HYo8Rf8$)~cy?RUOBmV%GD_Q>k0Q)<u$h=MB?-Xhq?KN#?
OIRoSntVU|QLCHN76*KB^sj!71~ktGu4huG!gbf57d7xdcNA7Ie*_=vCI0}vtBuyYL#}v_{VP$vy}17XuJhI1b_-oD{{R|*w({iv
0G<`f{{U&sE_}G;{oeZSr%IW@QxR5OOZGD@tY15U^m>u>yZ-<xd#~*Ie$OAzzOip^q-%mwLsy2WcYPn1d3|+1re^!KzbY^w#DCtX
-dSVsRw1{N@BLOJsb10;;{EUX`p}<f$^v_3;0kY>C;WW*bt~I<@~RIiOn<EB`?Z+)(Kp*Ar!XY_rsm|6?NrQ;Iw)EeBIhK~RmrBk
E;dFurM9(_SrPG&X^IjPl4>tG`_tvN<!p79THVc|%-3IXtXOKgzPEqnc`_nmxfrM0T_=R~^JOoS``zcEkMCA9ryhb;W{+C%&xSN|
Q(5uF&)c*9qf7q);;KK0{{R=SHAw#e;S<w7&!y>!{m=f!xZB(PS62D83*YPwK2KNkCz_~Fec;~@X`k^cgY8<ERJpnR=gt1-L0rDX
?DqcY`irOOw$_%=Sle2~1-u7hB2~AvFnN-~HhF3Me{!OO{t}ymi%mYuPPhL6p4YN&m;M79{{W3(>hZ#OoLu;?Q~v;;UH<^+v46d{
<X^_VBjY~AX1U@EQy=<O*W2XomQn8i0KS{0d9?b6#6J<*&Hn%hrKP@!VfP;P>VN$Q`_<fPIu@&O{*$bWW8{CS)1ZGY)*ttyU-gyd
I`)b@XQ}yZCatR^AM(J-<;4F0?8h4Xil6P*b{;>>bJVDEacEu(vzP5UrQOerH8}d(>EGU8`S_Fge>ycSAI3g5ks{X6X!>XTy6O6V
@BaYrui&p=(!4+RD4^5rG|{H|N2ghCm-%D<1zwNgy$@EjkNzcI2b;|Q0G`*k%O3je`p+rL?75Ex(7pp-UBrIJ;cJ*b>zseRfA^$(
3h%T(+5TNGW;FdK*Z!MbPS-O30OOojss8}NCGi_m=51F^)1&vk^Beh9%_G3tril-ms(8yz{{U~#j#mEw$FqvYrY=U&!o=fK_I0qh
K5nzD`Tqd!LAI}HKLP$4X_Efu!6N!k@7+KC%U$f6)`J1^zu`3db;O_Y>!)enWB&l-xum+6#2NnpMv~7>{{W`i#nf@P{rgOs!dQxi
-o^y_Mv*Ot?sT0CPt#-n0H$!qT34E`lco>&sC-!kxb-vb{{Y8phHVeS_j38ZB>2B^eJA|->2ht0{{S7!*I%RAd_C~N`(KCt8*10H
{{YX>(wayA0Kb#g600L#Qr?^5Ef-KZ@VA6@ZDvpT?jZ7D{{X*|)Q{l*02FwLeU|Fi!+IPa^yHFU-GATC5o<!<#6C0BCh}~&EoEeX
>LY*u0JP8=vYKCtFF)id;`wZU>5i8I$NvD4ADYfp4LM9S_$Bb;MIYN*&Ar6$AN;q~H6Pu7-wpCsulD}{hhEq0z8A67wW0q2JT$cO
?Nk2Re6iEy@aByK-f+`?-Esc_KUc5zxqtEgDm0%^*CqP~g)z7=e3RXO%bmabKQH>n{{UouHK=l#_p^AkL_f7|wC@gDf6o|y({CUB
-qnv6!Mzh((?+wXYuBPZO4og~@=xbne)I0P_am<V08P-WbRs5SHuq2;e)jAAZ~p*dzwC<PZl%8P=Z3sh;kXC<fSxT=PmlhbCX;`a
{{U>?%vyjO@WaJ6ULEiahx}5~+x?Z~veZS2d6NC22{ts6cWnLY?JPWTq3e-nNz`M!llz0^l|SBIwdFSd01)lGE#uRp>UVbOrg+95
?HxJ)0O|02l1Kjl1Nna%=ru>sb&vT7>G_d9e?32UDu3HW=72gU7d97iU-(>k7ZQKR)}KGiYjOVo#^nD1YN+b}02B0UEjssD)j!c+
O15jO>nXljVMPA`(3kzCu4C;w^{4!Rd`b4}fBE66NArK*<mdCR68)*XVRYXOW{XtOE_Ca;?!L?Ce6mI5GPm88eSf=GMn2M9rd2BY
IJ4P)2z*4b)czFdzAkSo&G8-W_OU<xb(-c+{gGC>oeRVornj!@H-GZ)r$H60KlSk^&nNyl<=4&s0JGo3Z7;*W3p^{MU+Mn<>n(TL
Px80lk-k>1NASmqwM*M;t$*!VlU>y=Zok}7`>6i_Nb2g-<&zaUobfs@iM}cS0EAP-UK!T42zU8<r`V_e0Cws>EB^pP+g#tpPZ1g7
@a~l;@;v_l5ZM0!<DO%G?6v0q0JKkx?R5VD4cT2wsCoB)ZCL*R)_>nWs@FT?uNs{~_rN-({mJtG0JdPA{(t&*lCG5<jO9~v)qGX2
<HlNbx7+^D_8l&J-}`GLc@h5r?9_>=T3N>*n{*yYJ$`EWe@^({ZE@ls6<^(Ime2nH6A!T2`Tqd(>mUCBXIh$v$JmL*ubDiF{{SrG
kIPT^4PAU3g-;b8UCW=fuZ?Ygvvi*f+R4&8tJ%LF+(-JeSE*_KB|2u4VWiq!M`<06owcX;ztzU8Ukv<2@wTb)6URw&fBpMw7*qSP
M%%xgcbbO3u9lPSTGXj;0)GeY(`9%4Pxmp2!%GwU$xE^6AGDW_?R-UGo({Iu{QHZ4^y#?U{{URppQm`2;U<gWO%p)7)~rqCg_IC|
sUOR@ieJ3nykC0xgGbcl)x1|0p{NN2erNiR_C<QepB0P61X9@fo9g9-_H_N2saN*Z9FI)B_{Xa0IF`p+{?)TT$3M*9_wgz}4}Q=W
_jV9p-B?BTkK@_?^?9DHrrOzP8kE+M$zvtF63C99FaA4ORvNYbkFO_#Bl|V*f*3#7{{RM8=J}SgjutXDm1#ytx?22u(yspib#-g0
TFL(08<YP49j>!T_?@HcAG)-^w!HHH0FNGC%JFz%)~(~k*M_|KKiHGZ{{Y99vggx0HK^UmX%*Ay_aF1Z`aiS(0N=SfR7(j=-ZkWX
L#ONZFaEatzxyBDuD40Q(0)m7h0K=m{{RGkFPr|(@8PeKbj!VGL>^SKdG>Mr$)kVX{{V%0r-b#(T~0J3TD|`Oo_i91{g%Ay*iKWf
olbM!f3)J0t*4PE{eA9zwV`UTkKDpH*O=+^UzoqpHT!G7`tNJ=f8(aLpuh2FU$W`1{^asO{x!)eHaCq!&><2@+hlca3BJZL_v?t$
wf$1ef2a6sQvU$98)p9i&|CUdzxYeE_`iEC<dA={b!yT707{NjZOnC3Y7&Wm*Gn0uNoirIY>MvF?H*_FB!B!(V%qqJO1S?3Q?1!a
{{U^)wNmiMvRJN2{{V66F`>}u7Lk9)q?b0I>_<CQq_&nhe6RROHE;Y2U;UU>WVsb;+G#y$4AZuQR5^?O5?k3n--18>Cbc7<#C})&
hyMW9f76ULkp<Mh^64~QWm|>~SN>Yf=5M41#-9eO98VS3i?36E{P2Pm{*_977Qpd$;!R&w`Tqdae`v`c{yLbay}Yu1=vn5h*~epN
7y49|@yY)HO&wOGk_7O-g?>q8(1f4$-e!~k0753VW0uCsA12b)J4pWkxf)bSd!syFZ}zU6AN{vleXhNr8Gq2t?fL%zo{(6{C-kG<
4Gk2ATbQGoW0?N{>7`DI6aMT=RPQy2U>R)>TX_Ef>FPLbfAnM4XZ$Bo!z0OQqgh=a`Qsh;oc{p%32AazgR|2twD=;eyIYI72l_3i
{{UfLHL3hv@erH)KSI!BpHP4KVQXt7&;J0}{y3;1@aOFf;~9VAYvPM94C#aZ+FgIZV~d6S>uAH5t&V!tKFRFbzOSNa5Wb<WYnpzY
7yR_PnPN};dc4&9Wz)6KKEvT3gEe0lU4PHugUPV}0D(;S{{Y8o&xU_zkB7QV(A9iL1?P-4fBF5_pU&C;09@j4k!#VB?5(2t5S^cL
6i+RG!kkRc4WGe(9sVHSW5>Ftk*8XJ&#V*qkthALU-h5xI@M2u`ZbN$ovLeEmGp=Hct)_r^8RMMM^KLbOAqzGWs-UR;(XPPma@qd
{%zO&FyC4oG)`v6Nzv@)&Yxiv5-0q(f8IO)0NX~Z<2Of%a%(qP*Yq7GU$a`v{iAmu$>c!m@_)4?pK>*<2ai+nAoDNnB-G>n3n)L)
^yU8mu9G*<art7gIteZ{tF1;?kHQf}asB;5Xxr?uf4lzxJsbVnrQ~QnADQldv@Uf`Uhn;6-|MbF-BnH@Pxg4NEmKLl)MD~=twT0w
pYjjW{{VAu{_pqO^sFsP>MbJH4KGEswt{=V`1OH4U-%P$vMB+DuH9?;_nD>3{{RxJPx)`MPcrlVx%|H(=9?X^m*M+wI@T}ri9e11
0C_9_0NY09q!Im+A1GaatKGhL{x<$5{{RZ+ZhS~CZk*|MvT9%L{{XAEPy1-!`z~uzO{kBV``JZj-1wd-{{Yc+TS;|Wi2nZok+oop
{<=%k{`t*eT}O4Q40wZ3lHx!4^0oclzx)gM<o^JHU{;N@{{W)L7nKr6ANsUN_Uxx(d5W`-?FoM0txf02ANqv*uv`BCy1(B40BqEE
H?qh3*=kFhlW*o%GvW<e)>yL_{IlKse>G`Fna@(82D5u>tJ=?}-3Y$VaE%=Q0Pa^YY2w>!9WHsTCALe863|boU4N>#+4ovM{wk?!
n%9#Q-Xzo{{?5?tQ{;l{?_4+D+}}fAHvCNZpMT?R_U|u~2mH5@K2*E^0D$zbZwZ9<hl!2G`!lBTr^U|(uiCA&Q7*rCIyafBUk|@8
`?cYA_d`loctG<9->sb&!{=C<Id8RVZ7S3I@_p*$yhW)+2BCRjrcLHstea9{)rEZp3UQ`<^=h)M@ea~mHGNh~&2v>STcOO2p1#0U
%ik73XKVeHr49Duu6i|O$784ckX&k-$lsg@VjJZBc&yd(J7+)bR;EJS-OF-v<oz>Ih}hHOG5p!95k=`x-!6!y7bB_gUx75Q5zeW9
ul<l8`e$E6_;2=D(5~&g+W{V<zy5pv?!I2qbqk#~M3x%*XW&=H-?7}Lmw$EBX|1WvNXDl$PTC*X%)jqp)qcaj_#poP;;EX4>>;Yp
7A$;AynnYJ&tF{lI_lfRHV84l<i&a>nc?`nuk}@}k3ZY;pPAa9>_OveJ^oePQ~v<KHrErb{>$GHbQyWjMfd%1uh#3I2bcc<mQ{hM
csTSiRdSQ{n4gdux51AX*nh{)gK=y1u4()YeINXN8RP!|wsrc!;$Me$*L(ci5BzexbH-l=EFLE@TNwWU;1!Kebn2r%WAm=(NR~cg
{&iMeKJFCr9eDcJy8KD_XLI3O@hPzV-}@EjI-RoEO~C!!l@Xd}SH5xCHEPOvV{el5+xv=|TRV5S#3cE3R!B<8v$&^bE2e6FpFp&a
?GkFT-Ov93Jkl};{q$+KKiKnIX4fK5?p1qjEm}>t^L?0mikeG13sc4ToBr9>O&835vfX%B;xCA}zVR-bYajgs?O<>Gh}q3pPY!tQ
!rSbY7kVY6Y0!O#{{XYDmdjSvFF)hg!&<cX{{WVg80_NyuT8nO@jTn@f3!4B4nO09)(J0X{{VqA;8($)c+V}l@ZXO7W;1_vY;?W*
KXC_>_P_jlJ8P)WJPv#jr~d$@>-sH#{y8rE-Ov4Nv9|bmqg+@={i))ee(q29CtF1S0KQVSbRUOa4bbKLUX!GOasL24=61Mm`|0v(
{h=Pr!P5Lk4d?nUi>_SXf7h;obN>LN9|E+Y(S9Rc$>kWdoi#t_wb$>P{`{?Vu}c|~_id7usBk((6m^%hH1=Lcooe11@jOv~r+icv
k^ca5Pw?XI{{X(a(WU$)@Yb$ln&)5f9;5#NP2PVm{{S6j&3a6BM1J&L{`2cmq&qIW-}&eN00F7?g>o3WXTzTiX&v<|yMOuN_O@UB
2NeGR_(eV$MsY8Ktz(n^o~<PR0NJah`%sW|sPzvKd1vgBAKlXSgXAgL*l1dR?{r-T$_W1e>4XZkr238B<TZ=^vtWO9Xh;3=R?|?5
;@1&Ya+hMuX*Jw`>Y<9O-^&~pziPj_Fh?AIW4`^nD=$*<9-pJw&8TV<2rcZ>%#up-pNA4^o-u<^{{V!}=1Y(GNA*b{wbSPxJFEWo
3GTnW@_p3l>sm+NGd&MQxw-Lm_nj}=Y;*(v0Bq;fKdf<nuU+&oMQ>{zt%Olp+rjcj0w&Z-^VoHNBI_rb(x1gQ`bME^e-yvy7vJ$N
)Jy%?oVV_0{Qg5o*y-+|3H#Y){{YC9=N}Vwt4#*l-&vpiT=v&GCGY)mxsUg3-}cde@#@_12D=n-b9LroPxW=?UleZQ*8CN%X<u+$
SxK|!{v`RA^;+6K@r=(L__c4UpN8KLd`fTazT2l;+`#is{rMo@2mVEdy>7$C66zXtmbK=8$Xd<`{{ZjgYR&rB&ALa3zu{$m$`}3|
zq<Q&rKQJqiT?mSVwMR!*ee&|U&c)`=iyz9z9QGH%=%yY6Z!M`fA!D*03EMG>fgFN->iGb(5>TbLc;4xA8P%@@SfIm{{Ws>QT^Y}
ypQ&*@ibbW!W+2$)&7wM?X}W;{*7Kw;-A_tMl!$H2is#euw6m+U-@Gw{{VWt+v1PLPZ4}U(`L6iO|_1npZBGD>A~P?DXBDLi^tQA
HxuYj2kX8R)jkhsA7;3>gHy57{{Yu-{xq(3KiUdk31}9Yd_FFZRkMaa`1O<JWd8E*O8GX!Q;<RS8=HyDA2!7EnNymdN}9$m-84RN
cg8XItI~OF8RdU!O=%Q+kHl}<ZvOzrS~vDpr-h=ovopm%o&M!{--^B`__M^(+RZKh0F!A4`ioKg70zonX$8r*0KgeJhp?<0tG2k1
pW*B)uAUN|IOuXz#n!3R+8!agwYf=ujDN9RME?L5@9r#q%Px&<pC|g{dg7q9lH>g=$^G7Hoc9KPb6R^in5wlS)Y*?$n$G$=_=J9Z
duFW*?};8KzOr??TQdy*03jYla-d0fBNc=aeLGYQ!Q1Itazv$8XL0cR#Yac+B5T*S-)Qn9ljQo>t7yL({0T0kmjN2dhw$9Tl&_v5
m_r_8KRsIeHJjM^gCarq-}q}8&{a1smM(O5K92F9jWo{}+~}Shvc9uV?J54#dq4d;#q(|d0D+v=Cx@etTk$W7JY(jbCpH%O{{Wt9
zr6hbuL)NG`Ihg<KPGEeMDaemq{ZcF_j@*0e^jzMzqC2!?;m9NdrP{q((QEnSwH21{{S5~#QKhzX`@|Tc(~bJ>Gq#|PY2Dv_-n&F
De>}18Xx#eEex9v{CwGe@in*c7vhGG;$H?!qv`iQXp>jEjT6lIWd8tqyxC#uMrW;07fw+-jXS^=5m>=}pzA(e#ORaxH$!wEKh69+
tvL<$kt`SSeWOOWN7*0oTFT$-$y=IMp`e#tE*W-51Tmz0{_n~1*FZG8%WDs{X;RzjHV^**A68HECe!>&{?%b4wwTWZ_?ub3y3D>L
wofzudRVJ}<JqrJv()wE{ne%3n|=QPY~+T#V)wuj+3eT6FMe(9<l=PSyUK6w*Ja^<h!^$)>^>^+{{H|X4EfL}nespDUUgarTxNQF
I`4~5{CfCS$^QWEE4TVp=r#WU6o|ih;K=^~-;Yv`O2N@}IJHmS+Uge9AN9}W{{Y8Z2D(cNtC>G_EMMyDi0X^xDNl90dAhHKc71f;
wEqC;0;wgphFAB#Xwzi>0AVietFMOQSch7@1?QQ_pZ9g0i{&|8J#{$Y{{Th!p%Q=BXkwH907h247M?RbJ|}51f809T{{V}vY(;VW
QOW-RT{hKO^i3{b`1;W-Wd8tu-Du_=h*A$3_xPKl{{Y~&*?;z>Ub3~<gg@zD5_Hl30Bs|UKk>$<r-w9nKYJCHn`!?2q<d<)*St5U
{{Y9`--Ji~aD#0~8p{j^iM9O>@BX{baVP%IRzI~g-}z&$_-Q}bgTt2>4gUa-Ra+k$SX_U{r-k)vzc2oLY<~X${0a8e_<Uz~Km2;x
9S{AzP|qa4_sl~dtw_yHI!#jG<4@Ip@85=FkN*Her)!#~v<!dSn%(uk{V_VMc3b}d?VJOBX2XA{-haq@;v|#r{{WUYC+tyw@qevp
X;;1o(7)spb)sAU0JbMqm;U}XUZ_T78cwCD^P>0;#XssHtWPB0`3_UQO6lx82Q;I|@t=yXwITliK2}lx0B2c$-!Odb{{RAdWw(m_
A?E)3#MT-A0ATsQ`UtIe@pg=Vd#Bp!+OPe3Y123UJiu0LM(%@Qqv(+T0B2~n5!hSF{{SrD`F?NqyR~gtzx?t40LYcg*=stb#HsdQ
2x?#U^zp<00J9TOUU-{S)2_r?w~0JCr1AT^XklyX&*&<BoTPJ9T~6#xFZmUfs%n;Y5dEuE)hw(n)Baj-tOwJ)Nv~Q7ErzaOll^n*
^R1j-SN(E>=l)e!{uS55n|Xh=b^D7O$<z2Ge=ZOE_nf!mTgE)3CW#y3mVvBG{{R$ZcfKT&58$-5Ws7(FQ@$fwrE{eGM)3~+0PRg{
P4La5{{YNCOONdr5B~sNCvHFQis<L@Cx>B+`#(&7GyZwOr`oeG{yH&Ck6OPn<{t}c(ntRQP5irb{duV8F48&MF9CR8Kp(n<T~8;^
=U+dV+rQoETGz>#v(%+UKl~*Z7f&Umx=oC7f73R&Wd1_3d`YM1w)P*|8veDbPZ!)Uq@G{eC2#p=v8VBWvs3XMF*)xNc#})eqJQlj
LMY_>klMrh$>neEtZU72S690A)UPahRCbpRpX;x`<(K;_8uR`&*xTvx=}~>ET`I=X;C;yB{{WYK{{YiZ@A|c1-eNeXm(sL|9CZ3{
Kk^j1lTx_<0H*%{yNN&Dg?Rq}zOz&>bsy~usO^5@KtFe~uWA>+f6X3Wms!Z4y8Z0Gf9I_^d5kK|SkOr??yA(*w_hh7N16Vw=lk^3
@}RD3#CpiL-*+(LK2a*89%DBmO+!<QH`br>(gbIB{^APetZr>=EC-4_M``xE%fFLB)Bga6{=R1a0Ay63W|kYjBU$+jkbh`uKfM0{
zi@7^7Wmomo?DyA&Y9)feY3Cb{JpmS0Q1d%t$P?eH!<bn@f^32%zSD1kafSecw)v=fByh2FK&<g{BHgl@r#-6VE+J*n@yJg0CRn3
UeEsk6EUn^2|mvJR!@k0OL^i8g3tS_aDGUKL0?5mmm%`?YRa^(Zfei=jWf;EHB6-YypBC9imN_shhj-^St9=cSN_dKH(lS}=CxXA
OCvbX6jq*}qTSxYTt$e_@zu}xMqb?J;j3O&XU>c$&Ky;^X6Ti1^mx;~Rr@!Q)}o{hDOF2icqSk6*jBcSe=eJS4a`H!`Rf4H=tpm@
WWC)^mrt4}=x6M&@jv@cC~PFZ`<3?Qhd-YZOOL-_k>9hAilowfS!)=V%Z<f;qx?J9BA&({H~WiS+}`Q)`06LJ*yw+3wew=EolirS
G28R5lfv5MURRYZJH!(kf%~uZbSWM;y%WiGofph6Tn~se4u6$;wzK6R9&EcSjJ$ZR<jhjnHX>Z7wSbSbiSp0I{{RHVf2Ymn#a|V8
&%-}t-xv2Cxv$d?i258;*gh-apNu{kx{fVFQ1YTN!8>ny;Ehjs`U-Ua0CdlsV~!#`sYNlZzSquo)4t3v@1*kUvGC`Df3zm@WV+4A
{P6p=+wBfMUSprLhQMr#S%zOP`{`QRpN9N99k<)`ZB)<leDKd5b~b+r?sW-xi_Aaw%~kOq!eL;1+fj3Cv+wWuma>(2n)@jqt>3-!
`LzE4fyY8zS_!<bFUyht0FJJG{{Z`EQ^V(e^1nYm?1Su4f7eQ}3^5qK)sOfEME+$tChsi(KFRH;-{pCU{{3os2g;6b`Da<*=)dyo
{<5rFKbIH&$>vnpzH-yNQN#P{jDOc(GKu6eMS^OYT*`me#XxhGseJhU%lpV<ll}Uk_Rc@nR&C>m<&gQbS%)!t_fd<^@?(m#bx#ml
=ynon8id|lU;8ops;m4=do5+^{vfr{?L6&6fhX?aME?L=EWg7PYy46l?$&Of2bp&ti9ARD03V<7<z*Z0ipO{HdNls6+qG%Pg((*x
veh+vukD`{50XEhPtrf<-~O6S{po+%=$~5g&m8!>S@12+v+)l?wfjZJg{l7l#P-+zf3#_tesB8e3HiU^RqC4Wiej+x{MmL#B<lwM
0Ihg;iu_>S6!^n$9;s-5uzX7lntj&)0QTem02=GV(>d!@vFw+c^^NU}I=+o__WL`iR%j<rxaeyuRPg}TbR9>-(_L&AmaiZD3;2Ip
`Fq0O5bwSV_^$WiCcAUz=sJYWb>Yk3`Q*Rz$Nc{Q6>>ilKWQ<h%Qc3D`}@zOb^ico)s(%|VfE^8kG#*V<M_dEs`z%tQ5QDwW(}7?
$NHOy{z(_}uMYU9`$Kp(&rG_twbrG+pJQzDE99L|;&!>JO7m)xNhA~QpUHrEae1fstCzo=U3p{eUVr|{Ual7@{{WwdlZwth%`>sM
_|f7^4MSJB@ZkQ-k6!YRl0I#Wi?huC0C?91@d#z|uZL~a%lpZXmL%$xTI%KGKnbs2G%3^A@nwjqSE)V4#>m_NGI*#ZxEDwMT7S4I
#*?SpYEpfk=Tl2ubTSS;m8UVXvA=@O+TX}Fv45pa-OXr0&TdabQ?2#JFbN0vcG4JOXr{O%h0Y@$w3d+1b1;tHDJ7Ww)kNM;;XoZV
)xEZ{ZKvE{P4;QC<V+F*(i*_Lj?&9fn%V+qfE)wd)~EItj4h^u#^*-VEWGdaYdi)V{{Xe~icLSl3vf5;9wgCp&>57a#m?ylKiP~m
Lh}P6;^Ois+RWTHlb^YsD)dbLA23}-`_{a+$R3%jxiVj!uB-jtm8GU>`gPeYc5Y!$R2i!RI~ne+`HFJ~`;^^FOM4rbm5<3kD_+m=
C*fCx{8y}M+E<BhW?O{|_CMVI>gFF`t$in<{>q*So@75@^Zx+bf0_RP@#=Omolj<b8x_sXjq9$TXu@e>@>oATdj9|_h7vx1w4eLp
zSY%#V@v-43~N7cw9@W1{WI-fZG-GmEO)Vg(>7T@)+KYA-|W$)c!t({UkG?h#TGYj{{TN$t#1eYw3DXVuV!WSsGlN1l7DxTHg-jd
xh=Pniyj2oD-H+V-(KzFf7uttKM(Zd;=9Rhb=y5O`MQOzta1rqx9>OmTRYd3r-Su<Gwq8dx1WgG>Kmv}?xlenZ<`#R%|WlUiHjA+
n+n}pT|?zO8S+TybNkgxWxcq#QELwQ6mLzR!-`2_x%)hKa-IHn$(d^IkY$ED;cIt?F!F=`TK@pRsT!Wk;lGJL@RhZnh4q_DFFf5Z
oqG%(OUi+NiF$RfY18a1EUn&cMgeci?E5S2^K0WqnPq}GqGhp~Qp0N*Fh{j|CxAXQUFlMNhgG=WW?@+7{_o!Z09pR`HRo5te<|zX
G5o*8KAML_{?76);=i~adVJ@8@AwRqlK6V&-djylJ#PBaE50pf^Y?v{QT#3c08GtE;cJ+d+6`w#lkG5HLHob@Y?Z%tac!V^I)Db>
?QiqL<@uZc0KB_v#geh_!d(9Fo)vo^68UFT)^#f@&-r@&`tFPVnlJq`HQRV&Lch3(e`5Se*5Hm0^*?Gz?$%%X=|S86)p<XTbQ}Ad
nLJ1Rl_s60UA%rrkpBQYtN#E^KlqyU-wCJorHmSemL!tTK3@L-`Q`r0R~1vL2E-PAEskD1K_;dD0A9XaZT|p#xc;?uWV*NJ>s#?n
r~P!(mv8;_h-+6*NT5Dd-hR>i55I28)3ter`k^TQ0JfFJb)5QKXqUh1J|f&7_wVAj{{YzqYNv&)wNLquYIpwt_Y~d#0HD>$?b_%5
KBJC*`tJhC{{W#?L*Q=(>W9t0@Wz;b>xI9U{{Wz3knBqj!><l`xtmMhC;c~?SwF37>HZYAwjc2?(rxYk0NaAmfB2fmkKxaP{IB#~
4&p!h=X)~$0POW*+rZu$gZDxmMLf^?irlaM&sqG<j-pLFS3Pd7kNg6c>{{sm0GE^h0D$$0{{RaA0K;G1)PL}6asL3t)V5y_ejWbv
&C)JB&-)17w*LV9eyGUWI#3*H8m6BI{dW=n0PM!H?yr0+Z=d+7{5B8#^Mci8m;V4A%~{j@4dA;!^*$8SKj3lspZXqas7TT{k{GR$
4WDyjD*piJHHaL=j=QUQDISfcYnMa&{{Y$FWQ+d(ON!sNi{gf$Oh;AIw6FT_C)(xz0LO5ZqYU0}nHSvu0Au_0v!ui3EPibTav2HW
EmKqd*1hAMZtwf)Wg^<e{{W7R*FoX$hJG9H_wRIxZf*Df02rSP{{ZhdTG-R)wvtaOPmsx4@mOsC09SP<k^RS`oa3!7T?|9v9TjfB
(xH2UC-7ZeNhMm3!=4zkNiMB)n;7Ty@)f_GZR7q~)N?9FAMa%U0LLlw9Q?&eEhcUGoTv9T9lNU`{{Z9F;`{Pe)y{s+=EMWZ{1wUS
I_=CCLrbu=jrBR>&)I*4f7+41g@0PkM@17eRMjHVEkx6N?*9NJ5J&#DXa4MKSs!J(2m4c5JM{?v0Mx@D`m04h-Tw3XzvWuPMf*M1
_O1Qj+V9`~T6ud`B>w=OaIf&M>S~6v-ds`8bo@pRwfoCiCG$;j8qMsYEazo(TC~wgD2iX+NB8T4)vtI09{uX+>oH5+FfL}^IH@6n
?o}6${VL*P{rb=%C?n66zT@~SzA@xDr6HHDfA8P^hgg4O)9&xzS=2w$?DQ|-{{Wu1PyVfT{{R*%q(uJD&}Y?dtvt!~7g%he``;)0
w4J}DN2_Qy+BSy(i%|O|!I5rmZm0hMRnOk7sMGh1Dpci(;y)U^d1GPWX*@T17niC?{{U^hy8b`C{-(Z3_=n<4pBNe9vD5zmcL%TD
73jaTSHxW#TD^OJ4*8;a#><~G``f>UkB9#N2lbhJF+RJje&c+N=1=?{QZ0QJ9-py_K5G+O+e^ssEm%owWd*F5tkpqX@5D_g`GRco
{2%Vu46(m@?TgUj7^%nBoqP~nGA}_$ZTP2ZFqrQdf4$9IUZa-A&XcH1XBU+h`ntFMvuuCk=vO~!b@p&irF5P%@E3}F7pp_0_^V1b
7qeQ&dSE|&75?t;_PwjAJq`)3<bHftf9l0#-~Rxu&(^vxh5ik>@z;*@4+PqoApYFd?R4)sK5r||lWy(4!n)7ePvF7$A@MHnz<=9c
+P*?8$#v!VZ0r8*68Km}+H1`6h+d|KYKE-CZCq&fVs+jJ)aA6*?WK?Ydo6yXd=>Ep)cQr7vi|@YEq+$`DiAe$Y@hjVwfcwfM$TCD
JwN@$r#XJ?^Knt!`g6lKplrrIdg*mJgccrW->zH2f4uT5u+$)n>>N>tsj=bKrygU@?+|Jqy_O;6{{YK6=H}3%x0lVXw&niLJe>ak
tE?SDd3)2X9&d>3!ONH3iNW~SPl`Ji7_ZNd+Lu$l(=Xpj{{WU3Z~PVd8{>zI><{&?&M(@d#4%iIlWG1@`6u}w`<2BHi1#7zGt0gk
Xx6uP4}UNGv#(ZP3hDa&(nB11ypQfWe+7BB!aJYzsp60mZzP?o-L$V3_;Su)>|Gky?OKQT)Bga9sISa*;G-Ew-ZV7ZKN0w5*UIrG
mG<jD`T9@2va@_(nhcgcZ<-V2`+~b=@fV2oS--OMT`D)Y+5Z3mO2^f{6yMwzy45vb^oRZkK2=)cm0#vM<xk!BPrW>!FaBL>2aeWG
-b9sRdzho<TE*4ogZ*j!-F&=Wr_l16a$bo40CoPb)N*PzpY!)#cjFI;XF`{YOKIbd4?p+s<@Ed2K8NuiN7bT&>caj%E_7KxI_UN$
GO5aXL^Evv0G3{5UGu-yk0!X&t6JP}ZiQ$jr-9|eQ95ONPGg~(^MCID0M+cOlMni9S$}T*@9v@U>B8&&deY@8<%!-e`RnD^ll*V-
)z`z@JtM{T-fi4gnt@BJE&G1aZzss#m)@?k#a<${@Z>i0AN1?HxAH8kp#K0{aWD5*`nO?TW#UUa4;SkCzkz&7<=yIfmWw3XjOqTP
Pq%;dP+R{1!1|uQEp0}RG_^9RE?AxYrJ;i0>zdTD-D?V%PcQvdlu!QvEaCpI-|0=f@dd4<Tzr-DPr;vyUL)3gAT-;n{{XjMXaTLH
wGwT*YgPGHb^i5P@khk?jfC@Q`qk9_U*Cp*mt}T+Qb#w|qIxflynmqHSY238FWTa`kI0b|{{UsLn7$@>+QY`)4ZXDSCGfM<^sA{L
S-<6^R}lTi{{VrdWZ(Q>(0nuYtE>5LbzM$>xod0pA^!k*tHb<r;_I&%YO-pV_M+BT+BPHle|!C^_3&5;N8V?djmO8~iKVW5Qr5gl
qQRqU;7>iT?;*VZ0G6p-%U_x0^JJHNl7FoK0B)+t{(N7({{WVCR#f$`YBb__Q>!VH%X9w#O?=9%momlvt+7!Pnw23WZhi%6a&2Ni
nnv{|tbM74pV$I$UwQiUsdVcr>${-^t+|qC=qcK!o|;s@W;X(9$KMP0NBGo?g3jrzr4vS<zC-dKN@Gte@AD+i`gYHHhhXcPg=RY!
tuO6tUoED?c6)uJBz{2F=8y3^#-1Fq{?5=fDD=p(#I?1wammm7dw2e|&o-ZO2J*kbzwoDhidO<y`Z8~-)OvR#yS~4_eBR$&PJ0=p
XUFGIZC$-i>ejaK-m7rFc(&NT?bTVdi`X}AUY_*q%>AT0lxo}<s_hhs)Ec{O`^pUw>E8+bMGljxTHQ-@Adw&BuhFlAemc>$s~CRY
{D1QFpEO_aFYednPMLKq7hmhE?Vs5@;sG8`k8>&6T@?M}&&JZ_`JbR#Z-*`JqDdq2-Z?+jx_rq}>K+k~{(0t;!g>rMG`aBI{{Z%H
`yYDU{{Y^P{{V@uyy{Zf^WvLdvVYUm1*EtC02TiLfmW#bTGbpSqda$C@C0ugk!#YvZupD)Gk7;&hwOII%i;Op^Zb|6{{VLqd7tY)
bN;QA{{Rwkn){<yvar0h`(1>w&m5of-anZ?@2c~SbHlN}?|iD6#O%RhuP=D~>(~DPW=&6A@pha2x1(6vS{QC@udj6JH$g1EOL-G{
7~c=hzcqM9xA2$8eh<^;)O<_fTZk<&<fO#@>wo^sU#lJ@&@E%MlQDT>xD8jsdS<(&-)LIKnfBXDs630PW>1yW*PT|cvp&xWOY1cK
)AG#6so2dlW=RQx6AVWu_kZryyBDz4+A*nJTWN5?4kg4NJ;pt2>OYOYv+0goOaA~4H`!qS08u>i{_<b;cYk@m+OM1SZ3a&c-#(SC
X+!r9>;AX>rD_#msfDW(d%^zz6*aF36Q^iiBe;DgZ{3kJ8S=mDoPXZ0r#u~|cyfCfHS4#z*DfxgUn1*Ke=+wz&Hk_MMz!&+)G<pY
V*SOx@K;&z{{Y3hzK?QjA=PBG(j=NM?GNAo0Lwr6Xa3!CVz8dj?7?F_pYG&+wQUZKer+Pw^{Z`1RJ)VNwbQ@5{{U?N0K5LtrP3_5
j|p7;t}Gog?&+X-cmDR@{<<&sTeVX7Z9ju=v=!An4fbJealSXX+5VNg`?E81y1MTZ+26f^yR_AMf1=%dpMJh}v^h_y!~XQ_?JsN|
C?%WyJ0HO$du6SgM~CfRPw!Gc`Df+H_bZg}geU$y1>M)~A^!l0bN>L-FXCxG-LBHoPckDn?xU0CPb2vM0N&kPH8wp8V4v$h*45}>
kNsEtwEqCEl=vd@{JDIep5MFt+cQ$7wXLA?FXFoW-}gTKa~pFYktMe#FZyX#Qai6J?3#y_KmI!DOo!|j^5WObk7xY%lXKO;o?n=5
{{YrjkukYaIlQ`&F8%7P$;bMi-N{o&cXcJwTTFj}W8eMyi3QGqKhiBz&hsSy0Dh*n5dQMgUotrp?o|kW-EaG^^^kd==WS>s`JQL{
6$}wBe|i45_m$IV&oA#L^L)y{NIuao`mebSY3Q@YboeFnf7SWEdVlCO2+~Jfx_$u%%l-cV{)bvjE+p9;lK$~4J576Mg)jm~{{XXp
4QN9(wZw^wo>AE<k3OL^c>e&Fl?1mtrIIN^BoL<encr&FS#^t8@1(G?ic8zTKh(qbQ~tU?MWp`1mi}KiUYK3%`O?`wTWFjA0BU_&
ti`=d)YNXgKs>z$ITFrK`H8>Fzy7_~{{Uy{P_~O<q=XuO-`~Ce0EwOd0KCooO<fz?mAT26<SxG@XKPSO1oy^2-NrYk`_(cvgt<<3
;rz*7ur*{JP?QSa)!_0a^FP1$(z)$Yf8D>EHDb?7pTKZh!N|nJWqIDEcq0?V7w<7%fv#fXe7?2jo+NpE&-FfEnO(Fg^BlG1?vd&6
MHlY{OCbaPCI)GGf50lfogtPS%UW7~sTP?QZj63e`SyPlzwE7davVf<mY-+3ju<87BlDf#{`&s_zH7w4X+MqDdVhw$;S|yC<hz$q
`9F*2`M&Dcw`+QqmcAIDUh!1XSi~gXZEgMReb$rx+VOu6d^bARjBS1)c+SS^eNu7u+Y4FG%V`sTtCMf{h_6QnPwgI7E>fxcxSWT<
ui47&A-nO%#2r3Se$aXLu+O*epZ06s{viA{wYTsjJ_EKgrN!Jk=aD}5mG_(T`?ctv6VT$k)pX&XGsyk?{{Zf%-Twf`tGBoCm9D>a
b>d5-{{SB!Bp>z2ecJT-&pM|p56r)hz6!e2N`IpB0&M>P$7|<lt-QIho|XDn`$haP7kXsEDE|Px-oHQmRiI0z+`X*7>mwD|m%4CM
mn@D(Xb6j%Q5V|c^18^Ma<n{{vybakp4=eoNa=L>idNRw7k2{IB;@w5y!<!&GWaj{gZL?>c;mxfGQR%+gvQ%UU$&duuQUB2SLThE
_<665w7Zz>?VeD6daI=PyTsZIw^Qi)?xUw0ul45E>7ny~-rM)8`Pqd`J<p+kWFHUsKScPutN4%NUcF_dS@=E)9XH*1c)Ig8{_p<z
YUaOdKOXo`;(x^bOU1ek{{WvQ$L>@9d3i}*Hw!MN9AkdppBU*-J*bXPL0bD`52|hCMGdx1OnTJbK*#?8TAgl#?LJj=CU(c%JMV-V
7xtft?5#{#`PRQvJ``x;!%c+$0C5(+CH<8?9ZPkoon~8XW8S|;d?%*EVQmCb#s09?yPj?$vDf%zAxU`s-EHdg%N?`#th+e;f&QkK
U7yUgLr1ffKZNlmE@>Ri{nwYxVcy<*{*`*=;<)oM{<1pd^?U29dAy(bW-FGpW81-D`J!^(Ik}1pDWsNO{$+k?e$jWIXx3(zr|;Un
?D)OnlVPSzeBZzAU!9*Bb(r-nQKB6~=CPwLYKOBZdnyJ8g8;gfH1l@wB-Qmd!~Xz>7}C-mI@jzra((-k{{UZc{{Yz6&0h{=wbO2`
Z|~0dA-Y%mtL%>rd{OXC?W`nfmdT&srHz!n$$57#+Bf_^;miL33jXs&{{Tvl{&~ONtzmN(u@sm-MDhLfar4#P8&%RT;{O0ezK&1$
9Y0pmV!w}(vUvXh)XblGE5tpXU*$fMy|e!So^Z(}RJn%l%Kh(^{{W#@tlnpvS@&LKpStpV%JPp?^Uof5Lc_&Y!q-)bBjuLaHqV(q
-LH&1VQ=vl;5UeV$!m3cd!*gGpJnqT+`C8qgI}N*wp-7YBsIWz%fJ@?AhDj;S<>uoqmyw>{{VS&UHCfjjK6raJp5e_X#1zn9v1zq
>@Ggb7O|w<*!iC({{Z0KUgzOoiuy*q_Dj7g=H26T{{UGW+pFb2i=VR9&xB%qPs0BI+B%dU^XvR^ZvG{&29HwL^s)A93z2J=+55Qs
xBme4tK5zXhA;SMi7ZV_H^hFaTWgWeHVw(7)%;DT=#~-Z&Aq>!{JUEu{{UMn{{XZ8&#QD5`Oo410NMxQR*SMLtx_wicq8%>*T|2`
+5Z4dKacgU{{Tq+ul4O9&vhn&W2)+N{E*G}e5k+Yn*RWGKb>+_$?8YpIw|J#&#<7=jhxf?k64yD^|{l_FCY4=Sik3lKlIPlzmB{c
#orT0fj%nDs_L42gTuZevWm(*O+M^b5VL%(UJv4*+DGDtiN4hl*S^A&{{YLatbS4_{0hA5Rq^+TwF_VDyX}7FfA%;0mDPsI<@Szz
PG=vocl!5>{5#<rjXzV<H9;Pr1oBy4*?#l>S~lxxm;QO0^PPX<M!T=yzwdmDcmDvs>yufoyrB=1zDWM!RVc25$no4G#OJOn)~AGx
Gs>xpoQrLAE-su)S<Q19GkJqQ+^ch4p^M6v<o^Kd)t_-}7w1XDg10%8@3~x(Y4Jxa&4lKo#cZICQnprcl|HI|{YjyiVV*d_BLZL6
y*J^vz)y&O5JFyA+I@#j&-{K}bpHUhX`h<CSKyEA@;ps+m-_XFZ9jMC$ufVgfBE4L`#!H<WmtGR+e)!W(%Z<lg*GB5%du-eXu$Z_
#J>-8e}$eMp2JE%>3cuYuV?=NTX5g|D*phpUozewKK11Fdiyi>l85Z}w^i}+{{UFkQ{1X$G)l3jU4Ld@M}9wj<)67v^8M<({L5J;
bn+ekgZ}^sypch2B9$cn09oXJ%PPE*X}|E3!7Z<s8G_1R^?%>pTqEjon^^5_zDIqD{_Se{AK4ct>=JqV)BE+^1IDhcBd)poH~h1%
cJkXCRV$ruQnW)Tv0S_C^SqI_ci#KoO3wcPgr@!C>k$6{wsoPDXvl7%XBB5J$-cFkd2TEX(2BDyH4Cji>+N=&N&e>V{R+9Oo`oND
dj9Ucuiy`fu5{lO+WAud02<ebv*JOD^iPG;`FiEAmCw$#IC&2f9(rf&$HCoO`%6f*m;HsWYqEwhAMXhj^GEFcb1(cO7Q_98ucWL$
e-{<i%zS1li}r^*uK04mZ@RFSO*ZHLoqp^80KFgFZ_2#uR{sEmlGA_Mw5YWxBmO&I-B14je%p`x=DlCU5KA0Cxvm3QORqQgQ-1EV
t5=lU2~XZQJ4y7db5$^nLu8-x>o@LS{`qgcTYCQhg`*bV>f??6=JQj}q}b~c`C6@|wZQa}tQ`vK%wtN|?qJ#f04#35eFymdwd7Wp
G4@y~a@&;i9dE!e>T$iSma)8l`W<}Z@x$OIm*RU5COE#scWeHk(EkAAt^Un@k$I?V)&c(Cp#7@f{(EWP{B5g=@fzsbxp;j403zf5
cwIoyzy3X3vZ=|`_h{3VPl+Fso+$9`_ky+S?Hg6o;(Yc00PJff9d_*9L3L|C?_mAMk>&iA_D}5#@Nu=_Z{j^J)9rKVyT5S<{Jcf|
-}k*M<jq&Y5@|Z8n`UH7c{hFZ{{Z5vs)jB#ebbK<fRzt=C$Rhs@wTf4^p+Ny)V8K=vUxiopZ*2q*VKL=f?Iu7#$9JszSLun&Hc{*
0NsA`{#tEX{QS^0X?#6>{i%)+e((GB^v}ZI+7tV1Ngs-0wt~;)M4$dzqkjtj0JWOp%rM;E{7&q<8_Dj-`bxqGtt7g>m+dfplW*Bk
BmV%8kMAva77~5F!W~v$`EUOKeMMXjhpru7IAWS#^>TmXmD=c2XHfeDU+NS0{{ZdpubHTQEg5qiANE|Q{$98FpYqfA>df)#5<~V|
xVOfi_uWgP+S=XP-OKi<;E?T)WBjh|Q_lv;e6Kf;{SL7<D;PYuztL?!c_-heYBti_Sbe|!8t&iE*!v{?>`z)262m02MRgzgx_-F~
wi;Y|t*@0Nd-hLTQ;{_eTJ_}r0GD6&f9=vj{{ZNb&F6meeKGvmH{E~V6tMpQ2mSndBxlZU=vT7I6U#0?arY}mcqH<YTz{{udq<jI
^+RNDTAHr4rP;-4_RVe~akI<v6ZenD`ze!L@`<6Wl6{_3jv2p$=l=kHt>}zkmUv``%r(uXwW?}=@(a;^$?|`%)PHyX00Q#<{av>3
-}cNYF28?se<%F#{{T~O{{Vj1?|;CJWy(?5N8-INDPg6VH7md4g4FKW{`8-5f8a*0*y*~?r@#ABSgkGO{{WY3FTMW&Z6*Hz;y*gA
WBZ7siq_URBmV$n<*kb(4+=zT%&J7uv$BTL6o%3m;I~h>kd3uryubPBO^V-O^2H9@5shk&E#8ECWJ4&E_<xSGFRs>05p4{=B;)j}
v#`0bc;y@X=>FwozwYgSv*m|mY4<8-YXyDGO-~q4JNPS?);y^#2fcN7=zO0y&Hn&bT!)DN0C#BQ{{S3yk5kb52b*h}hn56ZlYgtP
Jk_TAMgIVjIsX8bmD+g5>cdNi&eSgBj!*7?6aN6Zy;{7}T7v%mTuu9nfBE73Zolm}{>xsb6X7_jmaT53yT5|NN<Ms^e#d|LWf%M3
{7TnjE`@7v6~was{^QHo^U3@l_04~UYX`%S><Q%`E;RoDSN_FsT;KUN&vh^Su=(qLr!_;yK0o-T9di3l@V$uh{{XYLz3=@pin{F=
#J(ffE!V|5t*_hd?h3;U$evtZC*4)ADUVWz#9l4ewd<`YNByNf%U9X^uPHx=b#-3}X4kLv+fRmac$e%tXP+(9DE|QJyxR0B&yeDc
J>-2m;2hps^A^c2llPzOSE}i@aV3I9UPa+;TJKH2lGf@N<C4es6YTyk?#cMqrd#-`*8HG8T7TP0>Wq&k6-?&*f8k4AO2y;yx9_jd
@7fFCwceR@*Y>v3d4D(XSLt-Z+V0o=XBFjsKk!wDh^<~JV&7f#DjsCwenDR8a@t7o$sJRk*oyj><43@I{W9t9Y*YCA*Us9`fqSOO
<y^-n-}SBK4sV32c#q~eTbVx3`?`xiy2V+#KfROpG@evfAG)Q>BY$ZD+Gp;EUX`srpXMJoHCM>{KF%wu(X5sK0CnZl<z&jVVslou
qs`5C-wpm5-+0GZwX}-bPcMCSeh2t3tN5o=GX0oAZ~o<d&+u>HMYn~mRzYp^*2;<J;&Jhh!f$*L_+e||Egl%WzqpHEK<K(J+AVz9
Ya>U}VuEDT{{Zj0?qQBAc>JPkUPHpIiRL-GojU%{i(9|BSbCnVb^faA(z{!$t6tT?c#dx}AKiZibJT>QbYUkNp6rpCdj3}b04lg|
6Ka!3X#Q-O&1z~I<XV37D6gD8Hhf&R(rhL_Z>}1?@$?vKe4dAz{?J}Liq6{T#dH1Y_@?&e=T+3dd)7zaU6;g9h&Ns$x_L+3-om+!
B>w=*QE6LY>04u5MSg#D>^v`F_PK2|dq}@|JM2pKi$8&Sr-po=6l%ZmHi8FP=Cy)7zc2p)TD-5oB46#4zL(_k2mSG1TX+{xJ|oiL
O)JKhSJ+SATTl0^n;R)n_)eS@V<N_t;ZFu@dORAZh2#(p#y{X{y=$*)J{l3)>(P1kll+M^f5ZOub8vm9;m?mCit5+M(RGK|{{ZvJ
8~9uO>hzsz%G&DL;+8Gw_2M(whrQ&_r#{Q(e)spOS(m?MjCoTDF<lIi!yaM(09hqx-07ZtziRV;)&Bs`I`I!~CO_F?{{WscNB;e1
-q~PRO7PZw@0}m~vZ{=%U$f>ojb}&x(2F3){{RE8oqjX?4e;)*9&N2m8rG#g`(Lpp>24i=z5c@YYWhRP-XV`q`#rRANq?!|f5(-S
AM0js?|-s`_?+~ttuMgy+r>Tg_1D|AyTA4G{{RC20Mi)P_+uZfdRTm9s2mlr5v%5YXZ%L^PvXCZS5FSLU>?on{l)Ab@$dft?N=)V
kfdA@=2z*Ti##E1ty;Z?sbL)P{{V7$6_ft}9<P%AE`HB?g{G->toU-*{S#-&YX|(YZ~i8}mkF9ix5RwjFDI2hdMC{Ko}+Xn`zZnl
{{X+Uby4Eq%krWgWp=Z8OI9X-Ge)`n$NJBanQIu>-`d5PTmHH}&z`+sX#>ZpMo=;*f=OcgN%FkPkIst!0R0=v*+2LE%Cl>w%ZV^4
9uMCB>M!0&N=9)hzLsMZ6xwXUPL(Ca@rU<Njg<9vwSgu70G9WS_uu=KH$&xU(D3hrH4hT%f7$jV<Y#f&yQkj#g?&Tthv4smwCJI_
n@ls^^%GrjAp9%M{t@`L%fh;=%ja8*ySpj$?UDZg&ncH<SGRmT*9>Fqms0lq%hxShr)(&Dr_i1X(`|IglEBBzb>H6Ffo=Y#xqSu9
nk<)5OCO$z{{Ss3&}2Vowuj1#e)Qj2#KvdEpR{(FGuT~z>;1a;!sgZ_x}Va&N<KaKTkZO7(DJMEv&MRCx=yik7JucvbaQ*8QTWbp
%i|Q;yVE9{JXMQZIdv&uwTu2*JwfOUn@_&DvU}rix;S_z(y2n=1Az6{_>KPnvh0&Vwe9!bxr<FU>hASzEq~Tyis_+H;I6LEroJ!g
J`^7cJ{EjD@WUVYr}W8n9ZVtn_g7KJ_rKcv)$@$dM7NVAuV77maqx0~fQ#VkkA{C11(up8pY70U9)H=Vi{<;?cktu;wdH>qd@1ms
;pd91Zax_NPqOiiz6}2W^U_-;jk1d*iSkKT?T%`3CjF#74rspx*TK4Wk9VluNw0W&`$JIsU;MJ4%-Y+3y1(q#gSrG64PNc>8}^>@
H^dJr%T@5so*El(C(Rd4&*6{nSBz>i{jy&+PvfjzL#m&pilg_EabBJ9zRpSfMP=n${{Rx#n%diWlH$Ib{h9nHE&ja?(2Nb6XrmK6
RJme)j{FbPCA9GMm-~xfMQDg5wSW2P>t0Ln-%0W;p^7j0=C$m)WItq%wwJnm#wI+~3@;KSxblr~I_cFv)kSGutEfZ&04;I;vbha&
_i<;h6~j~BHp6?e*x_t#M3UxMe|cLrc3x>dZ~D5<)E-eU`Yd1e+M1WT&AiELcWD%#^~3v><=3mqeV$*3l)4*JFPG*-Ynj(H+i4?l
G)4aa>6`r3ve&o&0K6Vom;V4v>kClU^!v+S-G9LAf~9MpPlduuO%D<ApMkXb<^KRg)BL$VzX$H?=O2x~3w+Nm?lUjn`TkAYKiaRf
ZY_83y8i%{b>`aUm2Ih9&E}u=e<g886UkTIJ<8ZP)rT#Q&QBJ2TK@pTzw2$j*Bqb6P-vRyhse8%DAMBAbaej!fY;g{JNPN~zYac~
V>EB}yQacUi?M&_p4R>v`9sH_3S{t~nSY~8bA55YWYD^8xVM-6sQ&<oKiaRL!{cLD-KcziFDsP^b5lN=_#xx}0QgAsv^QRD-TjP<
_NhKq-@ESZUbXMmJ|K!e_?UlU>QTuf{{XB=H&^FJfP8JN_)Aoj#SfEt{(f5fd*PprzqE`Z9c%4!M*_S50C%6^RraqlF~V~G@*5r5
ek=Z6%SMlL({=9+-c9zQ7NZ}QpXxrtB~J#mqW!D)O?vVt&YSFHt#1n<yVC7%$@1i%a(}F@tHbcv$Er_jb$J`fAKd=`0Q*Z`N3%V7
NXqcutq<8>S{gRDap(MrJ*J)M{{3Zmj`00}8w~?ef`32f`)%BC#r;is2Z(N>I%JmC7k_j9SpC}be-X|0`I1<_)<N=5{{T&EQwaOV
9dkE}E<bf^rFd`t+uhCo0J4gXOD_?%hn0V-*xKBG)GiO;{{VVi)|0)gad|#h?<D^KSttJh6H%0wK%9Ah^xyvgv7peqZQ&b4ut;w1
ueC4Z*>ykv027MV`#I3<AiC0RW3ZBc;DV$?^L&r=zdy_S^<vh4wo4?kpWVUtE1pKkw0z$*%P*VeZ28iyB;)L}{{RG${mRXrZ13}>
`~LuO>e&WJV2kZv^3Uh2n9;wX`M=p?&H3d20MIL=(<YV)5P!=v8vK>bXw!eoBm2Go0K2XGSN{N>QvU#~oj>KDr9u^BplNY(B1pdY
`}JpNs)+Kv#teVEt2=jA$n&H`jVgZbPPLJ$f6EDG{{UC>Bi5zlahOlqt|Lej@4NiFYnjz`OZ&LK&7f)j0BVgn`(*zBEC|2s_mY!|
aea*4PB@c%vda=D{PcM?rFr*=^-Jwj2Sv5n2mJoeAO4G9{h6z^n?i;^^sQ1^H7n2gVdj6Ti9gworDS-X<79dBqe$vGPeMNd<9d~a
t+x4xn?1yzes}q$t{+tW-TwfW{{T$u(>!gb%V#WiNB%wDyu(_X%eszJ{<6F19F<M&0Y7v7%BAr$P_@xKJ$rv^{{SrQSwG-=e)UV?
_wz@acmA%p{{V`b?S<vI@Z@)XeZ|>r@PDzkwWs_;mk};lo<HG#h?kb|+Gx6`h%Bvi_{Q|Lo~G6{yQ^JEbvqmX0N=p=a!!@=ma%np
b8sf(7Pm4%{^!l|)X@0W`U!J?bR^kc=hZonGL|}>K8M=F<IbtC>bAPo{hhUq$Jt`Fc<p}UZ2tfn?lj+v9%uTSnB)Had>Li&cTcy|
=l=kSSD$hG8~$3C{uhS3Y5S<O?UDZgzq+-B2@{F0Mn~wDpX1o1{{UO5pZo5*B=Po%Ir6`>?c|gGyDffb!STyf{{WY(G5-L4wNjJg
drK#kYi7Uq+gC(mBhHtz?tYHzgH7=bu77s*;odg*A*O44<tP1T`xWzUk^4pXn?$<JrTxriKj8B>Fa7e>=z2Hpfpynew2A)!?Vj51
rBjnb%dLn0Q!`opo28Cl-9=b`@Xk8NoBpm!_5BO>o$z+2C;U!qBZ5Er>0aUB4;FkQ@lCIrFN>_~WPjkCR=(ONH?yk~<*yI^%KDxD
&$UPR*R}Wq_E)g9l_kH6f8$=&tKWD-L6ttk;*Bd(kN$dEy-lWkNbvT5<M}G%QU*1nT1QFX--WtHixPdB)<2THLd#5w(kk;SUyEK8
v^;8-NB##*)c!vBKF&WXJ!ag0!0S$E_c$enuUDb#8hzEYckeI!^GdgKuEvpKDQo7NpV~LW78~UL(~ti9uRHN??R}tTf3sbFm5i#!
CXvf(Ncxk+elxYSIP)vad|&ZXN7Ae(`&G<%{{VizHSy2wgMQ)T(#P)wcpr`aH~5>xvX8auuaW!+E1Fd$Q1tNlNYnU_r9LTs)1PMz
6^+lIUn6+$;y$tBo1rb-q48Yat*L5PQhxZ!{{RE45GIcWhm<~h$E^7hJsDK@ebS5|I6+-Sx9;Lk-B&vbXNab*t4GsyOTh$QR`VnD
r_IV`8hq!dd>o6zmU7Q`;_U)S;D7aZUPk4wp|r1tpAI$hb)N!ipJKZ|^3v7+0Q4&IZwlR?3~2se_KAW|`ELc(AG)tc@EOs*)%N=d
Bhj@<KIb3kw-x2$`Kli78a$rtj;i9uZy0!YQt*$6{{ZAK6dUcP{{Wu5KI<?0UbUs+i|KV=1ZlT&{{Y9rK+wPY$?~-~#1PAWWBs#h
50|UyC(oHbyua+!Uk~Ss@4>GuJwLQ=eowE>UR;j!eW+}V^8WT%;1pbG;?k`7GW3epi>NQJ;{EUL>%?cbW1P9N<M&m~c*j(iNAfhy
F4Ox<U(~<j*2nl){+mtx*oSufD_g{x_Nk}pw!R$jy`)->xp(*D{{WYJD8J{t&Hdj+?^dk5KNf&)?nK{i)UUpKtJ(hm*3JIU`zSw!
DYDVS>HZOiK=bZybr0<=TJMY7*N<+0>70M_&LP=<I-#g|e@VZ)^Sq#!AK$f}NG1OOzLeKx1OnsjQp+Fui2TZAk=@1n(`y&}0-rIp
k2BW1ALZK5C9bQjy}~E%;QrEYpZ%TH=aSiIx~`%9pJ}CACb9f*c!v6I{{Zk9{{ZEu`_=R;)_Wn2S#5mC?(3M>d>`T85D)DAeEqOL
Z!i5;e~Ejob<wC}QlBy58qbFOR15vC_fCxm@LK6#FaA8$<K8y-bzymS{%y3TNdExkycRxPeKD;3FW0Q%ll~Cj8fw~a{PTlR{{Tpf
{{SAY55->$HIZv|s`%sMCG>XNJdY;I);M=({(1Lm^|1JlGseZ?quBV*#yTH?yfrtKe{+B5_k`Vi-}lPb6{mP_#9kmDZ_spavRikR
q~X67ucj|P1^6pKvzqSfLYnIO=l(tI=9A2wqyGS&vi|__HOcs)CbX6fEb03{<%N<Wf1i|huWFri)`!nj!M}=H9w#S<EVSX|-5)yV
&~&V8v9Nykt#>-jmHz<S=kl#Q`8WRnudZuR(x#jOmc`9&e&;PkZH!p2Jc&HZVP4tryT<og!B}tQ*>MKlhaY~tGV0vhOSILCOSx>%
nGMFuCrwFR6-Kq6yndE^Eb;7D>})UO@+8?`LikToj{3zS1O7cfcmDl;TKqQn(JhRS*lXARPBx@7{{RwK*&hpjHCVrs6xZ03`~Lv*
+Ome97^~9f_o91ejdW;rt7)xei|^Oxuk8`=-v0nZ)ZXeVZ{6efmHJU{sn~1Qzq*z=K1^4Ud|~))YvSE9XpOJ$_BC|G^F5~{KP@A&
iy4x&d^Z_`TC}d`;updVPs6&T;wa^h=k=~nPw?l8G>f0L-D&=1zWtthI`^raDIK)&9_a^(q4V{gf4N&85zwa6Eoapwi~S-00MviG
TlQWVwzB^KiO#e?dH(<`6aN5;q}8=J`~Lv7Q?R|KIm2r@huZZyKkwcv4uAEXD_Tedmrp4b6xw`Q^I<d_#$G}`pB3e|n+(6ate_=~
W?IqHr<BSeu7)oRjapOXoKbFLIaDL?j)*U=QZFh&z3cQx_GI{56@`VZ%&Ggw+upoC_H+0Lf2v(Ws%m!9`Dbp*{R{YY;XmwH;k31n
X3e$J{1~2PYM#*ae+KC>T3V!0NB*+AxGjHmSw0_*DE31y$tV7YT?sz5%Q}aVQXJAUFAz!lq5l9p>yPmSAG)sp08#${Ra}O-Ylx(q
{#n-*Y)2{GfT7PL%`V~9B$eT`hxc_ot<}}P?!L(+@>b>X^5Xs0DhM9ePm9o3k5;ES_nCL@<FQNZxAzfACZTub$NvC4Q~v;Fu5(vQ
Q)xN!t7}r$zjXfq!CrmhPY^}qh^3aene>=WZekr)^T@G}GHmlJ5%htkd_PYaYLS1WYgesnXa4|Pm-xRE(zzcJ_@C`p31eVB)o|{x
Bq{FI+<Z`zS%XvX=YlQ;l22<Lw~?km`@YZn#rxmwRM4h+c#52s*VK*tG&Fl@Eqq7zpFPqi`!3J#{L5Y+@iV}d8lBwI>K3x6nfth1
K41IlzMJ^Hs@Q3MGq@L8%yQgMXKgSW*ZtO3{_o9SKX~)UHZpIPOQ`(6;N$zPS1)#{%TJcQK4yHQ@i*Yli1b}6M)4bcibJTz)54aw
OEkM<ZL)4v<~9fTTD=qC4~Q|R9}a8RcHUl#Yb^FV{{YwS^FHsHRy<MhC%|J&gGSXgt7{8LF0OBq3tJyDe>MLA>7;9x-n~`LdB?(S
D_QY>i*-ftm)mE!Gx^rB{{XB107d@**<}7I_hb9Y2gl-nafv@lJP#hTq3Nk6jdg8x9OwQ$br}BudY|>qW&X9;=vwZVZ!ep#cy9Me
pZF${4>~9R0Je$!YsY_Q?-1)c&w#Xh%}>q0l6}cP_mP8bYWfFAwu;=(b|(8&a(%>l`O2Re?J09WedX<rsbcqbm-=*{yZe#4`M>wi
TJz0n)@a0%pWWAYt!Ta%)IW8q>Gmlk>AgR9``wl1+Wv)WZT^d4f2%>{4>NohOv(QMk7l58k(Dw<EM9l|$vnUHf83^No@}B>W&QxJ
l~(G{R8RQz@deNQw}Lq-_D97304EwG{{ZsS=d_W3^b=YabE&nT?G~PNU%3ALX&)*}Z}qi-W&Z#PLH+TUK$HFfJxh&${-yr__x}KY
SxT9_OS2hdi9dDa`IT=&vKN}H`2PTw5Piz$=e_Z~_fUVt*FZv_^y4Ex{)JlFMxU=)%_gBIi}p!B-}^0$asL45S*)3&I!!<AX8t)u
TO*FQt}pGa?PQkj{@xGz?>fg^DAFRf5&f%L)vm4g{OKjv{{Rz;>2&=EO0v4lS|m}I{x|*Of8R}6BBpIY;;lYikm$nqQhlHD>jQ27
0KbiaS3c9?i-@y}Z8`?~{{ZsZfBqt;vRKovmXW1fv%ik#&)**JFYeZ<oHLD#<?xoBc`w?v31rp1KGge_f8alN^sAp}w1Qb9C(Hi;
(0|}HZh7pj)A!f1f4Q=$>JM#q_E~)Cdgu3Z?W!|O#l3$s&+@C3)vaQ<Fa4npnHpD1b8B^{-A^tz+5Z5x`>UPQp6)o_Qa^Y906gkC
9rVv6@jMcI_P%fK{{Ywj0Kh-HUSX`mESttZ)z`7=Dd+FH{^fZ;i|v1U<I36mfA8036z0Sk-XFa4<@+g?u)JJsCe<&dw6NbMl%8eN
$M@>qlQbzOtd-Hp4X@d5<?@f2sHc%Nbboy0m%eyUh<|5Tb-jK)PQqyI6IFxlU%dYSmbJ!epR?u8r+<BSt$1?hO*T7!<JCS^U-{`@
V`-XohuXC33$OU|w1Iq&_r-Sp9PrJ({-3JFsm&aA@=yMY&)<r>DPv^=hFB=b{POT$?8V}r7hmg_dU1@{>DxSq{{Wwl@+&J^_zkYf
<Ing+bXflYaQ^`6?x(NOYww1-J~bP?8ZWTv_MTVC2g~NOed@^5{vK(+Zoj&dN|(&D+xPzfx@)GMU}G%1nEdzgSM2@c9R}<BLOW?L
wEGzU0Mlnk{^eDR;Kz?XOWO|yT*#CC$8`JaU!?vg@V|#`^vU$CEdKy$UC;jjEKxpGiNEKgS21njd%Z#{L#=8*@h^k@77JKDSeO0<
T{Q8=GRseb55v2iUTO5{v@2LOyB)7<23zM}`Dn6ssyDw3HG^yCU3f<3IsX9Zg!{Jt0QNQd3*qkqX_`K>b^VJRbNT-O>)wBxtwVj`
?HbN0jis%%^l&47{{YDTFYeagSw??TluyikV@kf${K9Qy#B=!{A>CE<?O((i4*vkMUR<Vqn!d)-{t->$kBAqx-Wt1)!{){azqBrd
8@~Sl&E?1b-}_b1!|*>rzxcne_)E|8idlIccF!?VU%k8i>eJh!o>*xgIUgSQtIGRd+HXgf{@pFF#*Y?5{<`(jKlkh0d~@)3!@4d0
onfW5%pYq>Ene17-g&d9_}2sCUxr>6HWr$%hRwwD!34kBdS1_(-dO(t)>YH0Wh^yFbTE_S2B&`ym31Va@CU5TL*gC(0QYV`@3CEH
!jFZ%81b+6t<&AyrM<8Gdfh?)09^NN+x4jYNAO$3mUr*=YY**P1lzJ?_x|$J=M_2?WgcrBNce%`E3xH8Ad~)?)<oLwujYRD?KQV~
;rp#JLH0`z{=%JWr^ToQv4-#Wlm7s#^Zx*Wzuu}N+5C(((dE>?((bN&zxFFm*TbgHKea_3`qb7u3*wCvWSX_F?mxbj(D-r~wF!Q~
b#)XU+@;KI96$3M2BT%F5%#HUeouO?nl6ELE(PD&Ki{ue)czgnk;{t>ThHJB04yKw)&%|u7a!=pDbpmilm1vthvfeNzN$T`UsadL
!m{u;+5$^!`|tNF(Y!6CY4(!BZlVxL{mBxuw66?n{v5wg>~Hj>kME^>w}j;I?zb9gTK1Q+<Np93{{Vosb62g(Z9<Q|*xc~vgM2x4
rg_??i!YY{0P^0}e=;xo=Bn!d019E!A(K?oF22{L$^3S|^2`0`{{Z%C?K~}{YMLRtio^XX(m%QV?Z53;WoxEdUB~^Sr600fN#Fii
Kl?IA(!5HTnI5vk`$(Qu;U5*;=$eJTgW@^9)sOh{y8i&5i+|#dwmuk-D%V@E{{WV8>XJM^?i!25`V><6`X||b!uN78NdExmjqmWw
ANvnbd?AwN=EG6@SDE&NlVsoTQlIe5>GMWhr{B=0{WY$0TGq8o?Nj~{F9~^XdH(<}x3B)IPgDN@p-OutCa0_4>vMl#_%`Y&{D;}7
YX1OwD}VZD7yR^>{{TR(tqVfZ{5z$|Yp2C79ol)F<lQaAr|(H4e-l@ZeHlkZ@b-)0$YhGrFP`t`y19RvTZaDhjs8VC>I44(EWE0}
bN>K6YNwgy#T?#OP1K4irI*?_+Ie1NZlAoSE}v^9hm~m;mn3uSt4SQO`F~~p=a*1C;#g$qRUJ#_Il1h$NaTa~{EgB4l}_iwzuE#z
@pX~?&n~*C=DM^00G2!Bf)79b`>b2@s@?N-cm10M-~90TuAllZ^Q~eW#~b3ipZG@g2sCXj*ZX5oyZ-=JYM*^r{{R%9^Ugo^nz0|@
#Fp2e+M2{R*V^Om@+AKNmR3=J&pUYk0EgZBn)FEgKd0GR&uL+&{hUajyqJ8_&Hn&hB<j`3U-&P^TG9T`@gKySn_Cb0<EL6IbG%>l
(t7BpGoGisct6HnTf%=0Z9doH3!^BX<oh%~>t%25ulrT=gx(nVgW~ODQSltU6_ZMW?{AX^qx-m`wf_K?f4X0uO8W-S_I~(h4~Ykf
Ec`QjbE}`-+Rb~Y$#t_I^4V4RSu3CM&xEy;e;Ge>{(JeKKmGGwy$noZc^I50wD^yWb)N;r<`1`PSI_?dTsGT9{{Vj0xZe=zF=?Ob
q4Vtj0Oh57r;M~~4>D_8O+HxeAa?Wr0C`?(szGZ!vT1+2`$c**>s<1x;ZHZU(JXvJ71iB^*V+7ze3z<*(k&E^wb&W1Kj)3if4Khu
$7`_EbjuAC&-MU**Z#j`e}1{`Wpv#6z9-dZ`$MP6ZD)^@{p{CdUC%naBNLxXJyTPh+-cfTfA(!7B}e65PlUcJYaSW8Un0~rU-QI0
V%x)Ye#YCwwwDBsPS4%4)~>to^I6j^tfG$AIp>i+<bQdp)IFii?d44So8TYq4W@Xm!W&EP5?dyyn^FXxKQHYV{{U<LdVPA=(Kg!6
j;k|_bV~evw{3I5_x}LvKFe^Q!M?tc_(A(s>pBgA(XXNVb-&Aq=lPrd*~!&tx3V&+7}q|#_<``JNb!w>kF!ViiunWLH^MIwcxvK%
Ll~aZ&Po2~+}U4Md_4Hyp?JWj_EpjIKaSRa^{HLXr(vOZn$#Pk9GI?(bGgA%GNyiJYgbngOFZA%@>+eP@4^27EWhA2%wAnwUXIoG
*NwkteIHWaEre0mlWKpnEz$n~Rclo$abu^7<vvz|3$OX*TDD#szr2gi@~h}H{h9SoH}_FXT{eOHGvE2C=EW!PD=({>{e1aq&%k<}
)y{2Wl7FANSJb}%KWEFUtEg_ZG_P{-2kiBu>5`|~ZGY9*(4G+RHIAB7?AF=YT6;8eR>u>3H~48|rrRV@M;X|E=bd`?nWI|S#pQWb
pW(QE$qjS~bzJo~IbI@C82Wst%Mt$o1zU$x)Dz6KzlK<3lm0zt{uloM?5dQ)*6*aU{{Y)J+gY!rX;)*))C89vU;Ol)zE9S;D{~##
c=LQmO(bzWw36LjOXh#yHO=c#+SpnPtNm6-kN&!Rm4mHZ_@hCE{{XSC?XR@|0QvR4`_X^9C38BCxAuur>%@0a$s&EoQU3sRwdU96
?0fhO6n-vk3%_O6ZzPiH>groaB>w<W2m3$mRyL<Gf?#~zpY6S6c$?yuk7*ml=0=i6pWm+q@&5qr3!!O|Kl*%g+<AZMH`gVPpry^|
k4^C}j%{or{{UI%*N1q+;$^IIyt7=#UIFn7_Ma1%iq`)C{``E^;aZoE^=s>&wGBXQfBETJQ@~E4+fOs6L#@xJbia)jx(|rIwr>9b
eIy=!&oAZJ&aE7BD}Q-D@T7m*F4phGzwnf6*Y~&HTfyi50LveeHS+eXpHB7iMdyiiyZ-?6TOOX(O7v@+e63?qlgJ;!r#0PAEalyt
xQy%CbUv&2h5K4*TDSTxfuu!gZjx_EApPTiy)^Cf$t8G~i2g75i^Nx6RwUW~06h2CGo<KV9lwXnHuqTm{%e0m@H9G={{Y!Zkv)Id
+x%5uQl$xZIX|>(&OEgAIr!(-HGBU6-1&q5070*%{swq<=Rvm9d`Wq$+*(I<`<ti|55KqOtq%Zv9k#QJ{wkYTgpadj)PLQtp}rdY
GS}eIzv5JM>Fo^L(;I6nPBxu5+9)XCWma7E8PWI%YL~iyf~{k<`wfJid>3CP*=?@AXNG;={{VOX1z$&Kv&(ZF6GadGeMkMxmE|oi
t99hf{g?fn_KmNzXWZHS+V1VHr89k&(@@!OvE-V0Kfhl+Qm3>%NYmssujGn&UseAAStX<m{{Va%;pL7iZB~0v@235q?N?!`ys%hb
U0TbsJF8WJ5>K1v{`GJgoO*<jL3NMx&F#KQzC&A?my&srKb02AJi3=m`&3Y%^JDVTs06v6f7yK6c9Esu{{YipE)V<d^G}r0F*;5E
0Q1ZE>CT>AN{JVgk$GNRpY_t3=`4fJoA~RVM$z|35j@F!pZtEU$L2vV?`88UICS{D-!@yX_bTa3#aNv&*tcN^+wNfg2<xdYbsg4X
{{V8iEiuQH=J~(!(`9tpcpg-gTscvr5Bk@ZSbY8e0PWVjw1(a<GVWO8&+t|Sg{Rr#0#W>b-}{MHBh)c3l@we50PCGInxqX#&XsrP
`7;iB)mx1g!u&xste<81Ki>JOYb`?gxA}I_{sxv8)h;~G-+6PV@OgWyqwJi#yrwnHl(v$*-b_!k<aba0Cb4xpTT9DV{{UE$NB;m#
D{kWU`o>XpEwB82C(hzOm8%-|_E{|)eUQofy1^Y$JlDh)wz1-0wMpiD+td5?=3Xp^?GZtf{{Sr7y?;}NE-v%4fABqd$B51?Mo;eG
cYpTw*G?DRGp@bU%v0pK{nS;`>EFACu%(a7m;FzdS9Iy+^1tn+cFf_4)_8yHziIMrrSk4P^>m;3BL4t@*Q4mSwz`M!Z6f{LAIB&B
ykq#Q$gQtJ11zV^jyml0?Lz4Rw6&PeXC#X~W6E!1xU#Z}IIp!|?D-x?{{T@9CH9@AY8J3vU)sqf#1r|OJjPVn{no9^4N_fFD~W!~
6d&r*5;|_Xi1kC0<;Nl~da{gdK*ebljn<c<`4;zR(fybGy1~)o(TrNHg`e&>&-SUTru)#!pTxiHwQuV0cX27ze%CA?Wlf*#f8RCB
>socLxMP!5ibS~n3)J~uk7#QeQIVAk?A0FX*Zp7ow@>yfUsJiUyo^O3*{v=9{FO!>BH1lo*6Lri{Qm$X$?~?!tokvNPri@-UHre2
f8tEkds!QORwo_d?KA!nT>|IC2Gjj7Sei-G{+=b0Pu>3j<C|+=MeyB+hxEDE%ljs;bpCduKm7bkf7<r#TX0(WaX@Zh^W(Mqoc{ph
)jOGF^5wM~<No8C)9YSlUr~wXo+t26+vKsowDRV>{r;&3`x3*q`PVTYgFm$OzY`r(OODiEPX+a@)E|AKo<H%gT!L8!zW)H|-)D{p
e2?{i-~HoOZkMNleS7AA&p4p}0D!LM{{Y#mYIw6cm=onM4fqdU@IS@Z@aCg0{7ZaQYdzPI_kVjEZQQ?y&0fiG;Jd9q7P@%<07RKS
``1C^*ez`QPvKt_{hR(kd(!Kl`E|IH$o_1tU7n@kyIJGIe&ZY^bX3J0w6LDe@jiXjz7*+NM6+4n*xOGd{P10W3!$$b@rS{Pb%<Y6
@bB5J?$7+X`JXJ+_La|vbqJ-7Yx}>oK^kQ~O6Kf-9@^=5(@Ceti0;0BBm1B3)W;vnDwrtL`zOdc4~ca@4Bwp}#dg;+T1WCvYcxJ&
u>SzM-^7*MYF`Jx;Ud!i0Jl6l5AN<if*-&B^4HKFF!(#8__o9QKUJ_O<NiHwQ~hnbfAKZQcniSZH~3GiUE4`_{kfpe{{SCJAN+h;
e|C8P0KARfx<0v1XD8JqPtfPS7})8aAhnZ6zPtYbiMExr&kOzM{{U*cORoS}58T~YMLc8vS;_NJ;~xj<aCo0e__?87d7s%Y{{RyR
ZGYwB590p-fhBqswAQ-4gctS_$2=Elz6m{0*FAdQYAoKBA9t2Vi|XGCf3f6EQ^S5>jz7N+{{XrE@B2UO*3N;W=*CDbbxU6^+U@ov
(f<I;yubWSdWYEm0M2Wf)HExrd#|^fU-W<ZZlB*z?^iF@q*B9jm-NjWS@6cQo4rCoVL$HSx=*?O?4RAPrrOF~KI_fKH~#?R^zRH#
buBOKw_iTb+&W48Y5xH1)|Hl%b*0JnO!=07^27MNul9f4^sZ`?IwJ!s#a<ta#QHSWxy=6nehI&g8~y6@Uxr5N%USUrjj9~n89e_0
{g%DHYhY`D@kWjPnc|Bd5!%K703Uzow_p1!Q=?PtnAW53b01!5x@M1}+QFmgmeJb52i%1|>eY*xtSs$(<1dyfU$WZA``K!@?x+6%
mS5`Yfb_Y_X&AVMPbdCbRCiZU$WkN!03Psu@BRl`J0*{Q?zVrwS)b~~RBVdoCAEJuf0TU6iU=W(_p-(QuBHCuT79Nu{y8eO<noD9
))=;V5&ZQ;^O4@5vy08Oo6nN(Z|**|S@io@<&Nln{{H~(K?nS@inQmS?0Yo`ysx?U>YK+5cE4-7`}3o0{`UU>?^TB~D984zg8u-z
{{Tpx+7$l)fY&{%+e?WpWxCmMAIR`WU0tk#JqAzRf5)cbzx|_F@M)Jb#U7w7Bah5~zx;F*RedtXD{JqtL*@B!{r>>=tIoCk3(Wf@
K5qMg2LAw)=J~79bv+}<u#y{IJjwq6e^}QVS-p+rf)6KWZ|>JbBw<oK$Ic!#@J^5Zl`Yg?WRv}4&;G4H;8pV<k2ILH$tOM=)8n!E
{L8D^<Np5u-ST_MBlfSUzAow-Esm9ce$w3duj~%HH>a0ilb^c=?vhELt$CiG@Po&mDi?kz@k4!v4M{nlXZ`&9Kl@+7=K6iw^)R)+
nDVi7`MuNT82m4;YM1{2@h`Nwyz{>O?bpjqx$vc}zNtQ+d~RnDf6F)%YCrr6zLoKpg>@YlPeZFoWod6~&9D5kO7gu=Td=YFbfEpc
%6{TF{{WBv1zwdp{?PKOVLhM3dF{TCTI<ZxyuCQu!TbD4{4H5JhmCLT^`E!c-+ySGo=hBn$G+eB=l$x7T)4UMMyVQSd=qjYPrDEO
^Y^Q(@V|ikA7lQ7e%9KSrT+jeBYoIk_iMdN*`8FX`)M3Z?|pxL_UrL&Kif<H0HWPV<@sOjb*$g)EBG!zj{X$?0Jin(_c|wm^a~N<
4--RY3}<vP#vuLd-~3fz9|qrRXfFQAW8v$2ulV-!KY2Ne_<z}2*;OJ`IZk`Q{x;S;J1*I;?=<}V$%g3b=nn{f)t)`Hi#njP*C0Rg
-s|^wU-$7o_v2noqkKP?OuD<ixw^K!(RAPV`t!evRICe?(X|_!>-%3TM}rCei);S?EppTx^$)mwBl}tWI@P6u*Iv54(f9uVuk+*F
tN!et<6f~3j=mmhQm6bQelF9sDBu2CZ}Qvv*XEP>V^l(Jv~5D$RkQp50K5MH?5d5fzpGnI=P;7SPx<NhYR-RQ8i(sOmX!B#CDpE*
2BjRI^XqjSzxeKRS|&8JAL&+x$NsuUw!bWVKk=*L9*_S39v&&5KlR&nclO`4kHn<Rx6-}$`|n4!mtzm8`Jbk`B-%7m;#;`KnO$wJ
vtb0kxt2LU?WKNk_z(8p)_gmE_WS<;4e$Q|zjA-$uf=uuzwl8jy+Z5$CLRT{G5-M1bhNfvfA5vzquY4|vhOqW4%@{xKl0XHl{}t2
&?3j3t6GoyX^Q;O)IV-rdQ1NRI@iPgO{Aag$GiUdsP8{+uZwzd2g7=$y{DL;C)q6_SN{NkGb2`Rq@~c(IdprUq)qV)M}&UnUpBdY
TjM8(Y$YFS)h(d^0D;%#=B@iv{7=;k_gbd2CB?-50DbrW0FhpIs(f(qwx<*Qt56qq{{TwolxkHw=+LK6;%DifkAG?}45UvCTAX4y
Kh|b?`On9nwl$@{pZ$V7`9JTk{<VB^J|SJ*Mf=M^9{&K7`_)zlmspZJ0d>Rw0DtAIeyRM&ba8&q_(=5+7Jkq^H}MF3-$iM^_~85h
0Pq^~OV1VS+SH=L6}kTaNd7tJ`Q`rrd8(|sZOy&Z_P^P~%!B?}!27BjJsmIq0CV<B$mIV3t{baLbScEYt=ExDi*f#!6mCE9%Gv(V
nsWrxTHD9}09+ug-v#(zMAR?mw!JqA9QLxO7Of`6{ubL^u95I?YF3GLX|3B|rKbM?+{T_<zxehIRO&_rQ>Rw1!g<Y;$sN>x+7{x(
{{XiOS7)Yt9Mt?<_Kj0Yy0(%?`1>^R{{Rhr72*3`BI8T6u)ola+*XiAo6-+4zu-#M(P^I!G#x~L#IMS@^7i5spKty>A1hvcTzpSf
jsiyw;BSGtUZ0^uE~#tf-bwfNf2yv+{{Z3Eg{8}-U)X7Xy#D}D^TGFJL;N-9I%b(Ir<rS~{{W@i!T0TE{{UML{0h3AGS1gm(WlbB
%`6f5>hJPxWR!i{@@it_dQ|Ydy$b#l@XU7if9Y0*($XL9e7x6jrs*DRR=;5Kk~t>wGyTe@WVJD-e{mvhPxtGl@Z1)@S05yE-Ff@|
mBCV{IoZf=X*Pe__fBP&U-*|N?h*e0j<+YWwT{>OKg#|5{{Z;qQt;>5ZS@Q7Q_Ye7*ZYV*PnNaysO7h`o?R#y_rd$`_R^v;Gcm7q
drv>kmM#AP*(tIF{{W`7z+CIFxO-WQpJ@IKpLITOn{{>X1h#+i^9*or`SyQuv15?^zIeQ--Z}nF_0e){WF$9M_OB_s^8Eh*zKQ&J
sqCP+@}%=&^FMi4EhF-w@}fWAO4HLcjcN_@-T8i929Y6#*Bw9A{{VCNs$-{0F22=u50IW;+^FqR=2)M~wesYj`0C19$shVH)StYr
S#>%Q5+RZ&m(7dh{{YA8aPa>C%UnlOq*f7_^YhU5QOPgaB8%_VMwH|~Pl96?oBseT>v|XSGyB@eDfW1LqgqyJ<^KS!{{UA(sb|iL
Pu=;W%&i+}<$^CN)?Xuk@z!+4);pxSCx4gsD(06bnIw}7SsecWa+wl|u4TGSpXoBmpY8>!*F*Q8ZZ|rNZ~o{10251fX%mm#VhT?p
{{a47Ws}U={<F;8T14WKA9$Z@vGT?If8T_^_rKb%YUj%Gq>5WlBH};4v+liUOp;th{*`JZxKH>Cf559NP_mNZC-P<T<fSHSPA46&
{g&b{DkJ;P`Da`ns(*Dot<+zC{ae?f-bokPAMO7D>f@8=t~10I$I3x##Z@y}k@rs})@-7;$NI|6)8v*pGcRiFHOnl@@ZC%IK7W$A
i`0)0N`6n>rFt=u=1AGKAG!M^-|F9wlC?Bvmrs}d7GL}Bu;G$haU8YKY5rvXUDxjZ&rKGY={ioKs#*U4W8G>J{{W-O`_GcQONkBC
rs(|t0Nk%8(6upd5B7Ywad~n-@&5n?c77k!KF@V0`d5~YkF)){gJV-s)9qeqG+C{G*Zlk6{{UsI-A=;WP_>@cBPW?+mDcJIT}5l9
L*+~6LAvSR{hGp>NKM!8W)a)ne;sDcV<V2%?BKV*wY9a6_kU$y{>q@gwZF8N%D=Rh-{kou{{UjU7!BNaG5I%t==T;sKgsw0YOi;v
+TFz*vi|eSf0NAq<#S7Ou9riTg)MG5)Iab1e}1h#k@h)%;#Vw}NB(+!-nFNDrFoyeurYtRC(BjjOZ$0zs#iKJQ@6I3-+$Vze$OM-
1E<3#sXkBo$Rd3I0J_Yz(9JiQ`>(%Qzh?V9vR(fGtdg8-3Q^`cUl8a=Q(OB<gl_~Eo<#ou?-uia_FCy8(@d7hn7@H)q;SP&Yj@`v
cip_Rzx)ohtf!mouy_61Q7l2u=#|q?oBdR@_tP66>Z7aPVE+J~RC&j-{VOkN%r9nRPp6;WdDVxj>4r$7meB0DwEqBB{{ZZNcDosx
A>OEcn}2#epruUnxqLZb^FFPj{{W(1Kl<eV0G3k!0J9{2`!#Z22afB*z9Q6o8FLqxZt#C-*}(7qtNwZ_{{XY;Ub#M>_IXGBG_D)s
4u=jjZxl!SiS#W-E${v7Sw2Y@{{S9Z?4?@gEm|hBD3Y&Q+j)ogkyGrT!8z+%P^Z0fa}LKprRfsr9w<m+oBbbANqm(50BC;=c8Lg(
eQOh2htG!A?ks(x#$}#5>Fxe=RVf+7r*jDPu76yx7xoWro<D*A0NSq3Xg_tF)-B?F`caTdC%-&@y8Z1(50z(Y{{TGdJ8V3^y|oD)
Uh*RIeDC~nurHX-)!ypf*A}*$?<f8_KI|#|>Vnt(6Zf}A%&kku^FMV|9X!jwvfA43kN#WE{{V3+;v%!b5w%OHzj<*Z`RV@vvebTb
x`3QrO&6JV{{ZgN>JwcVptZ2ly!$_!ebjP)sir{;zw!5WciYGNv`@RftO=vF7V*8TF=C^IKG7}StA7`nBnkFZ{{V8We&zT6>&V!j
a-~RRxV4Wm$Nu7c)j~rP&GMcoyuU88b$v$a&e#21lbHVG5Jy@NLw)5BI@8Gi0De!M{{Y}L%b0GXi|n&Y7~lQM3yI}kDbzkZN#Z{z
!rmY7osWlhf3DRpo6S%5q}y0pw}YhdW{mUvOY!y0Huk^1`!1Jt_A6O-e-nQkiC%+w;M<uk9AC-iY5xG+)NZ7?-~Rw?{{Y6htzW?!
r;6|GZ9HAC+g<o(*Z2Pb*%n%CcHd~n`oA&%0J;9nbQ&Ii4ucoP*)(ld??wABf^-S|{XWZP*tIL9`BqQ*<e#l{9w5;*O=3AC)pZ#D
$^QT>VY2<)yMODWe@gByyf<uPNVLsEQq!PMxecw~?vwqWEwU?&@wSKJEk4)ncHTME_x}K^va<UuJFe~z-HluM`cvmJ<UAwC{t57x
hBaG#KxkiX)Gq!@SZ=2CpZ>aTfAwg+-n=)&_BUQP)@Sf%f$W9;p(fw$J!@x|YiPgp$NrhEeJOkJ$_*a-{u1wqcUK-Dzna(nCNc}J
+(ozjRi(UN^3!|#wS9gZrH6*khK;}3b&nNZ;`!h|>WlpID*ph}G>7D`M-PeiXO)P<`$OkV3*iNZiDCV#r0M7VUdvDR(0%DY;AWqz
X<9djv>Uy9Rkr=rr}4ku{{XIkoqZYN4HCmeX&da{XSaeJ{`2mnL+;m=c&ovG@R;km9*jr)OEjVVx2Qw^06l+(2>$@!PtW`Yx+&tl
td4)Ga>rxBJT>s?yh*Gd82Fw!W!xHTOKHAUjDOEhFZfr}^Q~VUNq3;=@J5E)QPl6J*{9iT{{UP4=KlbISG#I{8MU&Gd;IwjC+{co
Ke#K#S`BvVU4I`7VQG1*dAeVQG`CK%f6GgWzq|ea0Ht=uuQ|soKQGMVbe{`rmv`1MYfL0e`S57gzv>Ww&)vuT3;We`#NHdS{{V?T
jj9_hM&nl0C7MsNCzlq;lQr&N4!#)JXc}a~`s!Qjss8|dbvyq6t-F{10EqNj^M4WPCrH+OKjJ-C{yprjuJicYJwI+^^;5#Ub9;UN
00|5}9`N<FuncT#TVLZR{hHA61b!s&TIjYTMv7_mII@sW{*k|&e_GtoEG@J@A8Gz4@dJ4u+LpS8p)*hX1Ix-U``D<w1FXm5UlQvd
61+j?3qK3l2D5@c`ReRMQU3rs>-L>a3Y3bsUK;T~iuL$3`@3B?NB;mq`)}E;QGD2<{{W_+?Hb3{w0%=R@c#gvtwZ(;z42_elH+vm
5&r;Yy?9$|T3q^0ho;4Cs`$@X-KuIAPyYZeTmJy(r~4?Mbt><`zlIX)n)adbFT~l^e$79Tr^%`Ot2BxJvSj}N*=oJHm(^r>PJ!T0
7I=p0<NhW07BE^v_OCxtfua4^`?aC*1L2OV;JEbdQ&iWq*(^05E6JV>-Rs-DEw1Vpx<0r4mVe<S@kX<Ca$(b;JEPOpzVDqcMOyKl
O*P@-jVr)k7PXskZ}zQ;<o^Jww2E)_lC4j-E9&w*@J(r%;y04r+#~FQZ2thG)~<!&pB8HSCDQb-wfX-5@D=|6JGxg{rucSUTU3|f
o}HvzHHF0UzMpdGweNO+tMY5rJ_Oo$T0aA|-lJ?UwKyjGG#-EayUPQ7zc2A(s-`T`juKT57V$5_-A6#v{5h)K*xuhys$Bm2jkb3G
05;z*b!F-P0l$w>zS8wwMqMjVwDUwZNovzS{{XuG0BXL`@rQ=>j}>?-e+B8D2C}%nJFc&<Zmu@E@BaXnpX}qcb1-~1)Gs_Irt^It
jI^jX!LNVQ(Ec6Y#S#0p&Go~h`!xBhOx5*07Vl2*zNe;XHk1DV%dVk4m&?!hx7M$Tye<BfVmxi(`<n}kzx6t{pZ@?J+Z*ox0J~oC
dGO!<6K?^Ftw5WnxROsg)^z^>k4wb)W`q6$^@-tMg_`!i;bH#(2>sXC9v}2u-4^F_C!Y`ewU7RJ=jEvS;x>j{aS?bE#CCUDJ^uiR
JT>9{M$=MHvfA9h{zO+F?@9MJSEX6_dVdURmRDLYgLON3Ez|ur)^i@K1Uvr#*<aq(--lXcI<AYV=tD@kHpiWB!sEY}{{S!gbf5Fl
Kjow~>HZ9}&4h8wclL|BUz6>B#din%vzPMgTsVwT>d?X*Mww~gdyQB7KgB*Ai$}kjPd*!~RFiB{{{YWe_hLxvztX%jW#Wqmu<<pm
mHe7@*U5Ej^6y{y?!EVV*K%|ezp#*NHqrf`XZnfLbAR?VpQn62{nYx;g2(o4=9LGY@^5B};Xmh`k^BDu-&N*T#U7O`GN;hTw(!ZC
>U~E%pY=D;CfVX&`f2|FJ(vFg9<53IKMl-KYPvP0v>KXy_engzH~#sqn?-xO$fUc~G^1nw<o<F$`TqcFuIcvB#VgBg6jFZg%h~?L
a(iR8G>lt2S#<;U`G3)MOHHWz_V1NHySabXFZ)%}TS+gQ_VXW?Z}O(ky|S4k7PH#EpDbQPasL3zZ@S4Z`z=@Wn=7L%`g~IV0Luk=
6Zj>^@m75N<FR{7&6oU5Ww4fiv)wcoNwejOBDJZ%OS`(X(PBSgwEOT+<^KS!s9x@CIG~y@^uM*I`f5MRzaMtD{692zdSCWe_Fcc0
`=E#ZdfU0AOE&b2IHZa*X>x6B>`}MxljW*f$kL?K{{XY?Ws*-L{VI3g^0i3>A7HTZrH9P_0G1!`)9#?PxUe$X+WDVgPoMj|P-JH%
u7hxYw!BC#B+4(75B&9N!kP{qLkwRd{E$ce%IG8~Q`s!1?tcgHR3}f<?eG58Hy`xEfmq1Xw41F{%({!@kELrIXFu}NKau|c3f3<T
#J)*BOlkiBEb6wQ48LT9%9s1py{9Q$rhGqYxQNFT+ar<w{YmyHt?r})P?CC@;y<(g`%n@7@jgwJPDHwr*UgGupFjRPSj*llyARoI
;*<XX9HV@({`dR;0P@nAYis`iEMb@TasL1vS&lPzE=<33{#np#7=eNx^}cugbFEK0*Ud=3*sQ4}@~tE$97z8Fa;{lvf7zD5@ifES
e6PQM@X|Fj{J%Gx)1muOm;D-F_x}KfsvD_pGoSePts8IM&_s)kXDy^ji9Gom=d9+rmfrsW?6$ahB>w=GA9bnsFY7Fk{{Xr3JyN;4
i|p9`z`gU+?o9Qy9nOAHZuOmF!sb6a{TKWGf6Y|2KQwQ;lThCj{{YAR%GI#c?dOa4mqrKw0BsgU{{Vq^q?+eL1){%>+Uj`vwX^wW
{`jk?K5kQs)I7f^{j2wpzTcfcjVqScth8wE-c2r9KF=rj{%Y*C3s~*p{p`PPv-yA7m1~;UZDO#Jc(loW-KJgr{ptRz{hG|9&3r+p
#AW^O?<<qK(m3;NEkAd^@A;MJ9w4&wJi%OL%48U!mzwRPBc7~zO7OpzEp6GxJgUXd?`v+&CCqhG+~$FyWha(6i_ET?&sMem%Q{`%
uE{+A06q!7yI2u){Hs<k^l|3-RSecUo#vUXU)xwicP^nU(fNK(`sg)uj(Zzep|t-1QMK!Xvc3C3F-7uQ{{YVq?pI-_zuN7i((cA?
KH`73LBAl-wzJFTn7?-fANmzFAdBp;50%nA^?J(N`#vb`bp!j)^?&bTn{y;WFD};8@5fn8>Zc<<8KM_nRIx|$ZmP0bdG}IXLSw78
+DG;!)RKPf{Q9(Qyub9Tuk~_P6FPbrS5{F;<)8I+U;7LGTE#b+S0<dj{{WI<`9Hr}Y2{XTDC5PvQV-t8QGJig{{U6{y6K+N_mWk4
>^S|&rF0y|C)ls#{{T}hI!h~)+O_`AFQ}^WB))I@n#~Bzjv0UDtx8rd=C(e`7x$_SmfrPf%11eJpv%^|-xq0fY8nmpmF0iO#1j7i
-&=lP*1Nl#Z!lIx#9Q!cqwbkZ<h(J9?Hbne{b$-BTIh86Vv=7dQKxB<Y4(xY#TV}5sea_OsR8ylzIbYT803%3{{W_aYSpLjD#}B}
O^k=f`^b2#?MlmhPJiC5Ncs=Ln|tMXPyXXk{$?^gSI@fhe|!G`ebt*ATU&oKP{;a2pS%9`X2|!^#r9ZjKG%N#0LS-MwJnnB-X!}}
(RrWp(G%vWu&zSs{{TF{)>7R;Ew!)NBK_o#_vEWTY8M~5iYWfi{{Suj0KNXs+OIK|L-hND`;<f@FL<GIrOJ^YmgYbD;+0m$JNWfj
=8Nppou9}504%@Vr$uQNnQ7$BbuHYE{{ZXfs14M<WPVru`%jyFT#J;A8>?Br<?2}DkAKfhceak|IILloNk7=3Eidfl&8Cy*++E1K
{O9>o{jb8O@-+Vd-^FSEi6_hZ@9)vEpTarqZ~6;O{{Zkh&k$WmKjYKL{{Y9T+!}b3e4<Gc{k`>49XuIl)FJu*0C(hX^D23bO7~Wx
{wXc4tq1*d`?Se4D_f8BS$}sLf8+JGkokY@)LHW-^JV?V`xLpES2>HzU$R6z>s|4{pC^&`zx}G`(?TzI{lBdL0LW3`*$RIRlt=zq
NB-aZ^nU$1SABa25_wSn0IaT0#4~CZUS64D_Gi{E{{Yl^pYq9nigx;bwWMTdaJN==o+a@|?`?nLQQ^n_=lpzXKm1H9{{WA*Sk!H;
B-fzl{y{cPKmGn~pZhI#7FtYNJ**m3C-+06{{VT9-e&&*XqveOn%}>d?7zJEQ-7EIKf<+M*q%erwOtn1SdQM#PcQ6dM0>6O0LK!1
-_LDueiZN>sf$$cCD;6fJWqQi@&5p?QSw_w{{Vb^-|#B+PaEkN(xlSji_5sxU3BRG0PVNl{{X&Ib!GULXtemxhinhn{EJ^Q=70JJ
*$@4l{_KC9ZBDT@DV`1DuMVe=E}-z$rnTf+L#X|nd4KZzaR<#l@A_p3>;Bzlcz;j1@t(b`_=8Wejtvoi;!&nepZRr<{bY;&`+UFf
8uTqk;ii|ZYZ_LSrD^v%XV`3RU>iTy>DCt?>soL6Z#8;Wnc&MEGQ!tO&@4XBXJHD#1*(6~AzfcuIX<j-<M<jFtz7xHGF*I+dGIFR
m;IIgAA0kziXRAUE-gGO;cQ9e>bmq_^54v7*sSw@mG#X26PxU^c|^y(Kj)wRg<d)FJHn&GzA5lmi*B_Dqp;8}?q|LK0AtLyk$;tG
M-+2a!=EMmdeW`*e;8@nOX*Fh>HZt?^{sc(2qke8L;U+!A*X6K$3e019iEwcCF1MXdZwxNXn*B|a(?5?{{Xg?^%jfp>r?TzgW`#0
(!}%pO2yH+A1~SL{JoKRjsF0krE(v$e}eAqSH+rMvukguYI<LYZM5s`f6ohbXZ>EiSmG{^E_hGg7#C9bx56I|Z}j~y;qCC(yhlHi
KB;v)YS(vD{IU6e?h5GqN8q0tX#W5VEl#Q8O*Yh7!3B-3pQl0QZ1X>L<$2BS-+H~1#2Ov0zvIse=+|d3X~}c1T_%6!ullGzSt}3X
rk{PUuZ6rXY<|ln--#^WXZ-bBU*7qD`0Zi!qpe_%KKMuQqh0XDrm>;?P}lEttscVr{w4Zek^8ZzZ~M~uzw0X}_Ji<8gC_9)lYQZj
1zTxTX!@O?p70+!e<7y+CO@rxRWE~n(L9p)k6+VZkpA;z3HG^v-Tvq6TxZ3<3+VCqMjH!X?JxALPfW3YKX1?GTrTaaS^a$5>IaE<
+e`6Zj37QKu_XAf!<P%>XYN}V{{VXnNB;m!<nsRjrF5UO<3%@sr`CgcV*6Lr=LzKe(C?de*#7|9uSC_nAF6%3Q93P#Z~Qke*j+#6
-&WI!-waLu);{ZheQLMtjiy>%{4><%)1&fZ(|lK`L1{a|`~LvpZ~JE7H7b~|aJo2Oc<L>z^+DmeG`meJ>^6Ff{`zaL_45A!TGWTa
x?R4OnqHr4_dfm8{pr7=t#<za**;{xY_Wa1ME?N3f9<1H!=&kP%AabxlIrqL^>$XUf8(|0OA>ec1H?y#zp#96ZmmD$3*tEz)_?BX
>WII&lm6Q$$bZ{atC09U)*l&b78j9uA8xg_)KYjP^5uq9`5Cu=I`!WZ_&P5Tcyjwq)qc%sB(QF>wYC2MTMVi5N4szOwo_cp@@ZZn
ztA;XyH6lqSx;+wYX{z!%i7W}<0N$bxO)T6bq|O4el@zA?RLM|`kecuvehiVbBox1?aY7gr`}qvq}<>5TUfHxb*(G+kbdV-o6G&v
v;4ky`z)vCJ-sW|^-T|7*8GiB^|7DN@;}x2OZRrK;ZS&!!I4j;-P%k(&?kczP<`*T+q(Y%=wtYQ+NaK6u^Dxx-9%(rrt=6p<as}j
G-)<p=noX!?~ly+KI8n<%_GfA4J*T%rlI!ZC9cgsRQ~{<<WKo$H~lvQudQ|e0Aq_tyVI?&?PQP7we$Y~Kf7GgH%1+mu9qCJf6GZD
-2?vscl*_5)(g9NF0~CS%krcB#Gn4nX=%ED*)QMzCGmX!06K4uvAi#(-^r{^cc^@le9})p@V#JcUb{L~$NE&U#pTH#kv`A)>;39<
_SZ-KD%R65K%eXDUr$qU_NxJ5v&(_@em})gUHQLcxbU^qzw^)iT~uNOHg?fo3td2eq<Npg{rZwblSuJF(zOF526yw|ME>dfwa{8=
8M=mTLeeiIO-+evk^TC&c(+%2$_*<@{{T_{057xu0Lw4-YWdD*BGOp>%fGUI?I-#C`ilqcIhI(G&-l_0<Enqz+V#Y*$Di~60MAO)
{>Rh&w3i>h{yNOgQY*cbQfj_wi_5eA1W#}8R59JdC8U#0VHfWI0FJa?>&uQa6^EJTefO#tLhs3rEYw_l#hpIZZ9o1#rv2sD?;St5
wN~lk7hX~Q-Mn>Y%a%C))#mw^6%C|uJWuAr9`aA#M@X|W2;quX#vf%hKGkt7m1+wqf70*e`6IVazy94U2`rIG<$vFF%PL)JK18Xa
#s0C=&vg3Lf|!Rff2@+OBr#k{l3kxZND(~uNc}0|<|yQn?Am!|N|SLQwU*n<hqX<JvE@lERQ}Q5{-z#kAN7+@=Klb!{{WVB5z1bD
PAhq1wY49+t0nyZ0Qu=z8zQue&59`=Pvdu~Z1o8wn2tYpK~jy*rq<dhjC@jRc9KsI`c>SY_uWy4?Nk2%rAw$q40UzxW4E<WwRu81
sK~-mxz8qxpy52-QY4@LTc?=YYI&}-y*z)!t}AE%0B){H288iF*OhT6`=8#d$4gy9%rQkQ9%tX)o?U6p%p$Gietgd<i|n3$?=jLp
mv`{|wZ~pdEx$KW2;-mqWa;-_yQ|$gSgl{|63X`QCz$X(VBV&w_EaC)a*Krfn?7yy4D+3FBJxBwy>1}#{{Yr{R~K{T89#f3j=e7b
08+ZvCAz!6u#U##%-HD~ZRz|~=bGvhFYixR{{UW}-Tv?U)vX<jYRBC&(dF|wt$RN<Kj~Si<$0cO{)bvtZ7iR<in=6nn^v$w`SND1
C}jQWRzw`}TK3QOfmqAkWuscw34Gt*OS8|dts&*Om+f)gd7okaKkilvUB!79{d27=2qmzJNo*zaJpTao^u3}wqwt-!mvwayk!z}d
%Qt89KDB&W&14{xKfC#(f5y4kukCK_B#P*LlH=vr_0T2MQIs;>`SHoO?o`OJ)1-1mB+~x?1ODQpem`~Pd6wx;52wDN<$uS#Z$uB}
T2F2Mv-h97tgLCwWyhvP=6>p5zCZ7Zw>^jNWAduZdUV!hB@)LZZ&CSj$uE-(-d~qlSk%n^&j#xf#msda(8XI{Xp~L+@AZH4(y83M
M1JZTQi#l{kVj8P{nc4{Enod<s&glo5AJ`}(gK_R0IjHhcTv2<914m!hd?TWlv|FK2!<JY8nY#+JYuF*#ZiQ#ZHgX2{{Wsf47zu{
Y%RZ;&MCs#e#^n;rN~w&TUvQhW67yqJJjH2o`ce<2+lFjQC`RXjQ;@eFZ~9un7U-t7ema6@%_qt%)y?xQ};*Br9_55^&|I{1p0^C
;*drE0DZkoo@{X^nJiSLxtyX8=J{SvofL8Z034Npr)u}wrl~waIb?(GM+e>i0D*3<ka;qHso>K-#C(^F`~LvzKY2)_lfAT-^8R>j
2kz7O9qHN@E${x-(&PPSmY=~|dcT8hZ{d#D&HE&O#_9LJ@2b?&bp0<ywf@huwe!dKg;54{_qXx?0H^s|6Z`Z1#82X>zqhS52*=qi
rJhgv;pM0M-!*7nyxvw}i_eeyl~++)`RyRJw!1KY&wuvPtOc}y+-ZJPzHAayD+k!)jw3gp_o`p)_(}ULxS##BlB7*OD|-*!OXO$g
c-}qC^@wv3xw`Vd(QhKOl27_)x~EUFcKPl$Y^mY$u0Q3j&!lwS<~d``K4hQw&dO${P5%JzEq=}SE<fv@=Ss!W{2goI@g$bMZ1)%6
>+f!#&Youf0H%%nm2fMmx=X1pu`ieZ08Hu+wOU8}to_gKB|c)~GXUxG$1UI5kC!I@0F(QhD&N^6F(Aj8=6~alT8K>XdA@J{Ia!lM
C)?-yC9m4x{{UG$5&r-Nf4fTK<~faC?iat4TD$%IzLoo%Z~Az=f0zFNu>SzQt13MkRnYXitE*dI?Ok5?_w)YqZ=G;{?(N@o5LaM4
HxtVp@U-$EwB6)d$3K{xkNmXT{pG6ebqk1mt60Bz{{THI?p2O!N${WcJ%pE1-TC+Pzn^;l0Q2`R`#;^s-5%9#?4*uV7O`ykE1-u?
y8i%{zEjEl$rEic?R>dp{{V@6pYRDPN1>9E{_FR#d3EF;v>uliio6#Og`%6tyYUB!Ev+_e`JM#*+ke1uUgG*>QbXrw{`;;^#u|2?
<yl|(Si6H)vyC24?s>H7&yqrwIMf;TOAS6ddl=)5E%e}pKirLf`x^Pz;KzqGUkCg{hyD_Q8M*kIqh0G3xc>m2u-)$4{{USYI{G`r
(EXdkdaS_z0IRi@xQ~jz4!^YgIihM>XPNf@011BjAMbfaKi+-c?tHKR0DV_o99QCDR}K8V3tk`4?Qi}d__tHkEq`}w2A`xS`~p8d
PyBvLo(}}rYX1Nd;JTRkiKFQZ@c#g@J<R)ef8V(4PvFY`0K!M%IraEu7jx=bjPu=p*I$)({{Y_$$NM$XXi;hL-0C;?L_s|B?D_uy
yAR5%{{W#<sfY@6{n9&M2G~iwT_5-aAM)4#0Ew<&;*No%f5JCxZEPii-%Zu@%jZwDd7tX;QoSkzr`}8ci#BBc0Je&s`1NLdMeyWD
z}nFM(2nBbJvLdkZ2srZ_rKsZkG1ABIPFtTn@92d8qQDIHH7}opZ$r^x54@R$y_hMWYui-j~n<(+QZC&{A;QGi{#t;{jt2u{{W9y
uIoAukE-dh4Hr+jy12MD*I#P7x^I*2ztXthhq{0Ew}$*(f2B?23(ptoI*pXy^wk-5{{ZMaYhP+EQ__!z=8iA;ncYhQf6p6O{Kx+Q
3P*<8&;1ii)BeG3pL`FRS-;+stwCX}4NlezyvZBfefa+X>972>U;FB{(@XngKk0LStgKB8B(k*}aa_)Wq3Kp0GSzPH@#VqgYBotf
`ls_h)_>#m+uqL<pYbcx{>=u@lgLl?tp5P*HBtV_y3{;IntX@;JyXcv{@Z-iqETMaBK_5`mHW9o+2@n}iqF#R?yaHz*|ho6(ruBX
-^R7k?zFtsH52D~5l?I6qG!^Jt68ix53-;1xg@lL50m@bzGkhBPGajtwVzd=Nwv1}Jh}eWYySW|qL=uUf7;C^m~Ztlol@533y3CI
OTYK4vyv~f+aI!i{{YN+XW#zSMSW{8n+2zxE63;g@BZ~O5}%WGd8)^2Ybl=NPLg=$fBIw=s9Vozai`A}rLUJHpK`ZgK1cSJt7{g^
d+pT7e6K3hf2fW$NZw~pmw)kAV<6W|x`nNk)q(P4OI?%f_Wt!z)9meTAv&e}S1Bj%D_Jh>b-Q0G*6;mA_mTeoYV;C)qW$!_Ep|r)
3j`1R6E!JFT-<}K^$BE}f3n3C@%_)<Rk<U-me>0}+FhQ1`t6_I{{U<Knyi{<_CWhCpJ{U^+TDM7T32anW_+JGeWFj`O2uw-%+G_&
fO&IENcs+^VddRLb-p+M0G1zGxuofW@>jpV{{UA9@KpC#zrCExA0|JNn;{g@{L2T3MgIHMPwf8y^r<ebN8C!%x}06apXj0p{{XpA
T^T&DvYaRT6(fvFrVsh+{{SuD%&C$%qw^w))64VU{pP1>@Za0Z{*`Hi8h_79vE<DknJ4}6O&dg|GujyLw790<=cf6;*x686nZC;A
X}@<T+^b$+nfAFNKfIshdTL2)99~!P(kx_e<^JpaTz|*q{{S6PxwQ{3KkDTF0LLo(^X5e@LFJD-G+fi1jz8Vn{g=P`%3?tsyid=W
B$YZ^2_?^yNb*Bx<;C_-^>4m`#$(_<WKv2$)zzqNO~04td2#QmbG)}7>wZY*lgoOnma_e&BKubJ{{T$rG)CF-jHxWXQ~v<5B|3QQ
0sZ7Md7tc6e3<_L(QH3?C->g8Yz4KT!?&F!F-VDFwtW8prCh-sP`bXflIBmfU5_n3P5xicS_4!4<I54Z^8Wz2RP{Ymd_TNCe4p-9
j^-wG&!c8fvftdvaVPLrRq5Al?PR*K`%TmqzkmLn>gU;PE;##?>C$Z@2TQ-Xo(U7@dH!Ah0PO9g2Op{0&8|y4vdiR8B7Oe=@4b2E
y{FwIuNBw+IbNrzY4=zE0BV-POJtM%X2<?N_G^&WEbguRzcwzl(@sWg^Utx%aTN0Z0ITvJWlv=ONBXLg@^3Fxdsw;O_x}Ljs=jyc
YoaF`_>PLgYg^CU-NRQ^C5(RS_kZoyC7+w+8GrHm*n)pI%RlndeN2GpZM@rv&+fm~{GadE#4qLAf1-b@{{WtKn_+zvnTlG|wokL&
f78Aznnzp-p#K0!5t*xJNs1`tdr2<5zc228w^WXq72IFCmZeP=BeTuA{{UAX->kW=bbJRxYWA{4_OJP9l=w9d?D=H#ZFl+gmurI;
l@(bd{YRVp6z)}tQah`=uQ&KVxl+GB>{GXolkC5{^6DAhDJ&i@EBzt<<J63a<CpzRLYV30)X5+2ql#&KxhfgI@+DD4H-9p!T=}v^
RwU^3n>W+}jU*kZjz4)?vf9W`H3D1kV#O<t<T0menkaweom%qo{{SrUnw4TdD~c{F4T2xuRMJHsQ%^-IIqN_jY8wKJ**Jc*rqGY2
X$1!xzX}=*edgr$s!YaEGEKfX{*_Bmg_1r$xYe>Cc=rbxC#6!oLSQ-RwW`ddj{W?k{ppMS9y(N#>hfQ;Y7s~Ff0txG`!iA`63Kt&
%Qx=hPq|j#_n*F+8ksv7vRj9X$^G=-XQ3_qKkc0fYGglZlz+Jg{{R(F^FMnS5dQ%76kI}PANlY4)X)C_e0h}=eoy@IrPw6oL*{vu
z=sx}yNVI!NgYCv{f-#?*`=OLf4NpuPxAQx07gjv0P**!zR&*vJ*KN5uRG1<7;SB1f;wy;YnT2$rt<#)>77`UAM)Q79w8lJ{{YB)
st6pPy7NEjr53ODfAx_?{{XYni2S4G%@6v|`DrAda-#FD{{ZEbHquA`06iX{qF5k>_x|gBG6b65U);uIkNv-wWeE3Q^49Jz_aLb!
y|s!jHtI`{`{Q+4WC1^WC+>gNf6qB6f9((TQTG1;rj+Np($5A-AO6@f)qC6Dw8VniDN{dwlGq|--s$%@7Oxljo5X*)^HpoDBU-SE
3;Rt{IVAr8R{sF)rF6-4735#N5<&j_d#f}1KEut9EkH>h_Z{E=03NC@n1rNL+WEeBm*#)VPws!aQzSC^(f<I?PyHK9XJL2tm-2@x
{<HnM)q81fEle`S<YVqV1#=jW48CvtddmL*`z2Jow~J7<gUxR<Wc&B*R!zdT(FLTkOZ(50_|yLYiKEZQ`q;d~{^r`FLyXt0tuHkD
jVtW2Pv%bqbEJPa{Ipj4wZ9F$w6`G3ZLseC=imPIUU+|d%u)G&-}|he?9(od{{Z$i^xtLQ<-sXW;`#Rf01ZfUo^$X{-c2*XYo*;=
XZN=^w!1$3wsKrQlm7sGFUwu~+8fU<Sd4yTf5)Gmiw_L_io;EYDZG!cLlBSnU;SRzU&gdP#rBW*`-}eoAEhzIMp;b$>rjjT03-aB
Q&L+?`+2M;B1q?kNFCGrj=O83hSn=NaAJ%1pYqIn+y4OXs-Mq`%Fbhgk~8N#`@^<+rk~*ZTf4hoBl{~%Ip6$#LY=MoEoXcj@Zq=k
W#Oqc3t#k$t3jyE{`~SY{{ZaO*K4RQ^le7kD_fZi_A{sYy}x~S)$JQd7Fs@?qgwvrI~!Oa{oH?hVydlOz|Ku7Jug$bn=)A2-+526
AHC-P0K4uf;u&Ah`zg84+>d;lrT+lFYivVxXD{xwt@Hl?1ocV|L;nD!+|U02J^ujsnz8egKe2zaHVI;ue?RB_=H1Ev0DRVdZ{F(m
>eNMJ9DgN}f2^KY+gk1~pZC5`*+2M-h2j3luuJ~{-p_e;xi`HCaVh<ZEj;-r_w)US_tQ!9e)RtUc9zo0>+BFq_D?_We;@lbG8tsG
jvGk)&HH@${{VuVW|b{`*kS(wSnX>E&$s>Nt1M-#L&~?cmh1jqWS#uK?^85;$Y9gnXr_(i7QLkYBTbOqPYm%zEPh_k-TwgW)o%Mq
m+Z1>@p*Cia7VvnboqzOQ8u`X?6Tc{@Od9|?x**v{B~BaVl8F=09OR^e2?z6GwJZyN9K?EWxl0`!_2mVPx<dR??2tF`N))vZ4XbH
&{%^XnQ<QHpZl-<+Sf_^$$r&-eD{t1M5`BaY7kmU_E>n2<WDdAwKdzH`Q`Jz-Ibdltv%J$lKHa#0JHpmb2OH^j3ZOJ()_R9TJ8D%
_nW`_tyX`quC53Ae7hs7R?8KHGD~aw&oAWP{qO$9k&LAhIpCH*-5>Nw{{ZplrH$=l{m+#g@<~=^hFiGg0zSX%rr-Ynj;&U7u>Sy6
X+e=2-F>4TSNh2R0M=9w(#F;!{=ekkQqSdC#pJ~o{IjWlbS+c&KfLlk<)sG2DZkPG0MTOm`}R~*e(%hwciP*<9KY-5kNE1G-)es{
FDw0L&rI3{9ck{Z;_|J3-+2<Cwev0_OnjFS$66CX6q3OVU+Vmio&Ny7)UtU<Ao9Q2-~Q!GHRdb%{#WjEESDek&WZfr`C~8dAMez+
w^3V4;xpyPB}W|oY&rXtl*l8WHva&*w7TCT{{YK6OnshT-pl4mB~h9IWIomAe)6J*IHdmom#;5B^3tiZXuz5X<-ETT%P)~1{WSKg
x>S)7<l4jg&zeW74`cp|_VPb>zh~e3^>a&xX)Qe8H_MNI{0Znrh4^lww}s}GUoJ{M)#gisF#YHKGpOc*!r;gLhyJ7Q)RtE^n8mH!
zq|hc$13?z1EGc?E^ejSAN!v*KK{cod9jHu;Qs#r-D;ohK41NGpZ#>yj`lJi`3gz?<ug7*oo_46@}j6`PcFhstE;cL>YG20=B*3Z
B9G6yGXCxg&wn=Wh)pw7KUVUs_DgCxdgpaJue5*5FZFVK_0i4c{{X7F`6T`d!qha6v)xbSU&lOirvCu=9cdXDGtGQcW%hfowM2h+
Bi2s%zvYxw)_AHJWQI@nE0%e@$$xtlb<>f@GRB`bm(TnSE26cYD~=_uXNua>=ZngMAN6%|An7ay!Cf>n#d#HS_Rz~8{WPt8J>j>O
I^?KzQjxn1a@tG#pgg+Ll0URX)A%bnBj5Yjg<OZt&-&Wu<u$o2tHU3pb$M<yzbp5kZ>TfoL;jT&9!;-Et0QAV8`!`53Wj0j%jS7M
yQe|>&o40fcNGlQI*0E(*}v7*^AtJSE6@1!i}#V$cbCi_R)2VDlidSqCE__MYh;#7PdCZ`09i|%VkN(s-lAJiFON30U{AA;Hd?CB
YMcK6gUq9xE>_z08Hf%l(27s>n5o*#7`EqiPcRwifC`mkWf&D^-o&6I826?;54fN?3*Lt-ff$Up1@L_-;@@Hpb4rpyv7wc+#PTZG
^5%p`5XR2b?iVN-1ZOYM^rx(0Q_q<`PR68oB|c(#dGDI1YjeHaN!54@=|?b!NJOVGClyxcAdQDkwQNUmGBn6`^Ne~_cThS77b7i>
KPsfm+B+D0*)F8I^0rmze|ayR{{TGy0C`on`M<jV0G@R`GE4rtAN%)8M+A$5td(BZ$&<|Ue6QWqvPs2R@*<Ca?!S2@OiajNeUOj(
X;L_g{cb8RFU|h|u5~IzF5&+GMgIU-T10G$Oh`X{QRXQ>a}k%!#as}@1YS_-{r>>HQYV?^^VYN-%=@V!k7P!x!3EdP_PKn${{ZsE
KlWy=1h$Gl-pSkh{{X>In`u0+Gd@~>ex$pV<Bt(X72L6Zu?OC!Jc8O^vS;^|W6KuNd8hdQ0OhCg(-AJ@ia+$PBmIxO(*FRxKot|s
kN!P8uQPx9wQ4lG&zmg9KlVJjf)6*%@_ee6KlGpaX+dLSgY6cQQ49og<oR-c<CJ;vTg%ta{{Ue=;#4B$TW|REu(pH#2F(8e_svm|
U1B`uk0TP`MgFp<j^_UW%uZwH`231@k$q?|BZ__R{{StjO+>i+Exw?afA`+XygaGm^P=AL!2ut=iq<F({q;g6uRdMOk?;NwyS9Td
cKKtj^GMLe9}$13f8eG__fT;Zv46n+Z~S(o$hbecoBi~ltCak|u}jh~FZe&dMBioq09!P__R$fy{{X<Mz_qjz`Cd?tPx|RsQYh`>
#6y8j!g4dCo9z((<}W@o{{U?1p)O?~>aC#v0CV@%po<@y`=KO%@DG*g>n_jT5wrcYspTh{MHEpuHkWs1Py1)((nkbVlK%jy-~Qj;
tEO&0(j(rV->7y&=6O+hU+tw+8X=x<Klef(K00Dri-D6D{d1&Ljys<w8@-?O%^=*VOL0CV@_ygvN&I7FBJa=zrKs~fv2*_2QJy%Y
lkAqZzGgqy{{RhHc9+UXtRnIU_x}LDRiwJPu!;d|YvxZox8L^r%~vf)7!K6@vn)0qSMKEh09~>DKZdAIG{=+sLRe(|$H{9AE9vs%
7gt;S&z=7Ohpku|eTAL0m;V4{{{UC$^+vl5y^>h1lV|SyjlXmI&s6X1r2WtKh5fge1Rrq|?ti^cf$ePm%Mb4!PnvnrK5B4+SC)Bh
;r-kH0HsOzebuA{cFAk@U$VqUpC;Y!AKgVCHA!s$0Bn+YrSm+wA9`&5JXM`O-s|iyE!?rEpZmv#KfP9Mth|XWWX?8!1u!fA^5R^}
7y3W?&7Z{eV8au|1V&#j<M<(~XN-R5_n*N|jvJUI^G1{sPw(ckF_l6H?X6_}^s`CkLH)z>)REf=&)epTD9`um^d?E7>-)6+1WJy3
IV6{l-Jicq$C!xN!zcP()RHHeR!`ZW{p^w9HdL1~3CB_8(6(M=uuF6EtQ4$g%xBz*bqRSpEkC(g^Zw#gnlInhuC03#uPw98`94a_
pUso)AM(%3rDIxSV@Yo1o?kb}w@PFW6n3|#r0)WvQz7$wtp5PZI$4wcSkpF<6TETTC9nLvBpd$#;8k8bue3!0mS5gnM^2j8@5@ml
TK@p8{{WtQX`^A$q((2Y%P;$M_fOvWzw*ug<r6=j{;DtbDmjn(xTU)P08t;wQUpRzv46+ei~Wj*WItuco&NnzG?5Q7Un_lPM)JkJ
DQM+P)+7%;WBXV8e<$Hp;6H2M<$tUGKlka^vtT4y{{TmW`qQqbK5Q1YAMF1Cz}lqLjJUV`*Wb5}ts}}JIsM<6{;snl`%HW7FUOG_
8>2`++N}*1KQceH-Cch3`;|nS5Zd{1q*qe@@=BUX>?4cIiZ3tA{^#-4ErIyVpYPQ6t1X}U-=0tUXG{yQC)y(7g|g4?ZmoRy-|ki0
Y0ue{&89uXqkryX{{YZv7cwwzVA8Gs0DCQ@k^ca|>JPPA#~1Fu<){4gty}92QsOT%8)5Q%{{ZjTJ2lm<<gQ`)Hh-^&{&`WcOHta6
pKE!KG)s^9X6an4$>q!Y-}Q0*{{Sw!mH8r%_rJTUnx3B&o@ADz_$axRNcA{9R@y6%-rB`;<<9J%?qax&TThzO>N!kbyOaK!dVT8j
jZVl$T-wX~zx;Z*O=V>sUZ0sKuBvi4s>VigKbSvtEnM^Ek7UtB`@iF?`!D$P7QSEaApVte&X!8u`^HC2rA_8V(z-ZaFE%)3hPgc?
aa}Yxkbl!k<*08&)U<W;e3*xqT2RL%kjLiBS&`5Fuhaf|X0<He{#w>X=B1nOi^`Uj?Pii%A&>W8YySYAm2EnH{;;XBMRLM8yKkzq
&2=a4xUCtJ9crYJ-1^p0k<c*{{(AoatE(UK%lB7xT_L)E^|I2vl)i62>gs^A2#Q1gm*z-+=cR01HJp}SUzhXMI3fub?xLg&Vjt>w
s3ev(EIhdCNupS=aZW*=txi~hTxapD!AH!6Hptr#Y9>Plf4X{9qAx9WnrYgpjz2ng4omeLrnQ_;BTShs(A6v7viYv@#O6YCk^D6I
WXy#;yyBdSS~9H{%TyMzPBS6NlI-A)^$P_#@?UZ8X=Sr_lQ1p@d7?{6qd&WRR+i9Zee%TQt}uF2i!&=MxX(DJtan)X&QGm4BYzj(
p~y#RB>rr?{{YK6xoYys7d@n^%LFm(6MXVjh`JonbA)vEzG(8X{B>ZD-G8b70H$<^gSAO#{-l2MHMNYYM&d^Y{IZs(j@U;RlN4XO
MB<||?w9P*pPl~z@!GKpc|*(d3)75wOx}bsxG`og-bYf(e&CPz>EG*zm-lJu2G99v@>L1S#0J>E4*vim{{RJ6X`=rCmuv(6<yqP1
N#(`&KaKwYy-_4zz56Av`iTDk*FXNtMZ=h<9jqY#0LP@Cy#6|pJw6+Lo?)xrRDRU~x454GpWUCoMU8pN^G_eo6j5)-@zp6UWx@Xd
(Q*F(9cj$IL{5CFrw^Sc{C)iY0PsDvB_V&+b&LMl$NUvSf3<z968`c(@4w4eqqnrS{{U700Ff%Tqae8Q{{Vdz0Rdq^2k&m<gUtJt
G>?9{jQNv)*D+0w4>$d6!~WUS_OG&ECNG{kWwFU`X%X{;Bg~_0vQ3XG_kZ7}Guz2B8*59Cw07V3YS;R`{%pVS3JAE!51C4Q*v2BG
$=?_s-2VW+slRId)^RV%{2pC2CR#-t$!{Rv{D1FJw0WLq-lX%RpCUPSy#b{E0G5K82v_~^^2T8`16v6D$yOdP<v-Y{-d91NGLB)z
_92n(zvJF7^`GDV8i(w{KlPTff4>XWm-)YW=Ej>o{W08SGcVu%3Py-$+2tSV%#Z&7T@65&KV*l@`z&M3f4C|~dzgQ8Znkg!;N4YZ
o5+{T7Q5vB{RPH139e;$o=>?a{INv;0OD%A(CSb{{*!mJ{s;3eX+G5qmp*6jKK}sUME?NLX{~MN-%k`#Tu1)H{NFV*O@^#Ker;mI
+&|y{0Ctl0%3V)X@}ly*i&R{GA9|&9zfazul1V;9NPhJsHn%pGujdbu{{Yue15;7+2il^JPqC-mgJ<8xP4-zN*>iL=CDZTO{>ZD-
&0;N~wljHtXZpHwLM{)L{;%xjq{31o^8CqXmR^*WuNRy#YbWm${de#sTT2@#%6Xq?^Ar1$ed?apDC8Vl?oapWT$fWqt*nAUn_E!-
0N<(Mv%Y@*T2$|O7n$WFMzvk8yubPQ{{X*#euFDXlio)%Y>LKT_uj0mu_RfO_v8J_&xY$gG|Qj(AInpJYGe0CIQjnNKZJ(~Y*<q@
(f#O+5jSl9^-#T<>B4y;q>d|z{Oj-DK$3q2MdkT%d0*-Wp1<vHros{BB)PVT{^)<KkLMrnRvpqy6tYEkF8%)iy!k77>+Mew#JtrH
-A8{vlsEZsY{esLWLFl4<j4H5kN0uaSDG*0f7eZ${{Y&l=eY9xzbE&VN@70B{{X)I-u?do@G358$Wrnyt~bm6qBtFY?XUNirB5n3
W0d~@-xV~U^25#f<oo+Px*hz%J=fWGeXDmr^UD;CNCa_P%l`mPANP;`+f;G9ap=xJ)z3Tm4xjA*0D6fhAM0g5?o@tcU+QI=gG&`7
5nTTOqRTGJZ)(d2@5L=HyFWJ`Rbt0HzD@;aDI0R4&8y2L&-z#Vd;b9Fbs~9RX)?wA`i2{tl`-Xh>ZP*K`DB(aGFg6lzoh9gNoqAu
wf^!*{&fE3Q__sL68`|F#s2_){^e}M<~U@F{(4ri0_oHRy|P$zNa|#sY5xFoX=zncQHXz{L~3hD{?iZcrv2akhg3;;>GIF}uQ#nv
9h|;ga@}9t{{XrCHCs;-M<>}w`n{h!@2j$DlHJOlY@fKMj2?mZn63W+(Pfi){{Vild`sc`YrC)QOB3W=Z2A8HcmB4z7t<_!$v(};
$^FWT={fU!uifnV>O!237~9;NS3mO3n_~}`r^n}Ai@)~&0E_+vwbMuapCHUNmvyH_=6$dK06?a6{6{ydX`Ww~b>ID6a$YBs>}2_I
eg6RVE6_DGi|oJaYmC;C{{YMX09zl}<aDhfV^iTg&wRhylaKlCpCkVOw^A(JJzCaawT|k4EB78kET8YO{u<3rCH?GMBm4X7sUB>O
k4S$qx{FybW3FdNc)Xw8S4(gF6@^I}LPpK1f1=gPZz@0Cd9_y6&)I+JrCo)`*=r+m{g@H|0Kn^F(oZrU-&RGh?=4gQdR6!*=01Lv
oQ+Fw<wqBr<x<+u6~t8}5=C(pNwP0CI_5Si3qc(>%<}&L3cKV@=Jfq)FS7Y^`MIFD$GGSi0mVuQZuKfgB+sQ-`wssA^`|ruVkMDr
nv@ud`_OD7#W7=a<cbJ)ko6IOckpT#kRd9)DncE{6fKH4-2G2lY$B{vbGVlEram^-fYak&nL5;RKvN`~nnmxamSg~w^rv|yMFOX|
gY7Ia{4}N+0;pbslPSkbkl`(%IqlZ7{MhH*c4rypwB|(&oBE2ScF3sAJ?fG(ZpTv&Kh;&+JAbpu=99nhs3DIqnz}w-m3*fd_x?Ia
NT#FvRfXwRK%?c8_kVx;^=2j6{<5nMwQqiFLm7)N$saU~-zI8Ly&Wv7r7?<TNv@@6XL;g799t06jM<I<0N(xznEdhdq>9`jbDzCQ
2QnC#2h5UBzxNiM{*dGMLZ!C0kAeN#ovn#JXP9Z+&QnR5*EV*u%ZWhq5~+Qk%j2i}30scjhZw37=~G=DrsT$+iN!}ZF{L`ZzY#@a
wzuWt1AqQIS@$+~R)4*S;XmiKY0qUHy9;|zBMVJyDXrq><(&J9Xy{YwW<xib{;FC_n66-#{U`Su{^ybNZ~p*$`?Yx5TFVr2TgT)S
>9dN8?^SyQSfz|gr*7_XoYVC*a&jxjbrw9Vd4fuo*i9Jy<)--m0N?wSFW9U%ynkjJzr9g;0^B!AHvQfGsTH|-k~s&-Rm0tR(Zpi?
-adE!`&D>aTcRbLMhbs)Ri7mP0MB`UI$>b_%(D8Lojk<<09H4pQ)x{7MmAHP1;O%8&HZUGYUSs=g%6b-$n!tB{n}*7B%i$!e*QX#
1Vj7dzMCv!Vunt9ue(8?vl8nO!{*9A-=?h6M|B*h{#sH%47RdKb^FNw0J%=QhV5EAi+N($e)2kJH3j(<-7ZJ(ZEbh{^Y`Dp`KWp2
cxSqh{{Xn3+^H?D3#{@e+Rxsr&bPX9M&|5KANy(ZRa|7Vz4S&AY&ZF7{-z({rid=S%HkP6(kA==0N$oCD-#Q8WRK1F=}lcj5>EFK
2?Sqo{{RrC79!Iiu)DC2_p)LS+;89a>C;bXVK3Mv^B?VWmNz!56WUl>h!g8pUhyErD;Jq3{Ihrd8lH4j$zw|bP(|i>iT(Pq_O68f
@64!*O#FGKtwX29Yi;Hqnf+;eW><<E<;Xn0_9^h={yn`u{Z7i+M?jyAOcE(=+A@O_;}bblv06Cdu~{yqK5u%w@yOAB?mX}Q3Va%M
v@xJk_!S$smm+Pgb&1aB&h%n5GCj}wt$`{VT_VFuGu>Ll9CO`#@;ylMJKTAEZ1kx`oM=Rn{PMz_KY9q}>2f3HO&{6g{{X(~DHj~c
{{Spgd%a#!`^hUlNlRZtYmbqUvq-o|hDn6h-gn$isaa5gXKLaozjprsBftA~qjzwz#q-7+YImwBD#>F7!Hi{}nhvULuX?^+jPm~g
&pp4bH_6BDyzerukMy4`%g)DYWyssJ$oV(aoAVW&KFRyvH_P%Wn2t{??O*4bv#7$5!#l9t+t-?*a@!<^JaEas@}SWa(fFQOe8}n-
oO!s-NW&Zd01Bx*q<M5524(vZC;c<3Q%xM4`CBUHqH`@}YQMae4Ay?kT*D*A(exFyY@TmPyuU89l2!iTttA;15<^V3yu=Lw1cMl;
gY%44hz<{#L?lsu8>?G?^jM<*09jVzoPDVx^1FQXLeVps3H$Z24eX}3vP4N19&2Cu_5T2XQ~a>@zq+vUWB&ke?^6;|=gh?;-8ZE(
A)jTrw3a_MQ5{%1tclOru^lxU-|V>Ze~zq4dWZg5P!TibgC1PoUdqUlJGgGVqcQU9cv``D9&o!K*0LDj0Y=8~sA1~XzGfjc%IY@K
#~a0+@%eSyOK4>vNhWI^fAxQrIPOhD$NWd9-A8oyU+W`!$+CU%f2Bhle`WpO`%a(UuHVI0F?{f2<n*p5_gZG6fW#+henMWmVtKP>
=AYiWt3TdEYnOwS@~f!RM>Umbg+F-ENamNz{&lAe-)H8bM4`|gE1exk)qr__{d&{2oXN5*{{YKM#I|kwGhGInVos6Pay6&$7WC-+
xo3)}5yd3G_0E!5Lj38)1bP1eyfu$4%?acqy+I_ED#^e7V9iAj&r(-0a>}lU=l=k&S&{s`D$H`6=Abtv^SsQ7Xaov~uQcQwVxKX9
v9<;&Qbkdb_o=VmnYZ4TF(|Z>mQYFO>rq^su4%jQG3ijq+riBS%VNH8NT;diG?EN1>SD=+2ORTNVe=5(6a+|mipta<_YMb5q}A(_
pPcoqo6=f0CbXumWZD1O
"""

CODE_LINES = ['import math', 'import numpy as np', 'from PIL import Image, ImageDraw', 'from PIL import ImageFont, ImageFilter', '', 'COLS = 160', 'RAMP = " .:-=+*#%@"', 'BG = (5, 5, 20)', 'BAND_W, BAND_H = 720, 448', 'FPS = 30', '', 'def load_photo(path):', '    img = Image.open(path).convert("RGB")', '    return np.array(img).astype(np.float32)', '', 'def enhance(frame):', '    frame = np.clip(frame, 0, 255)', '    gray = frame.mean(axis=2, keepdims=True)', '    frame = gray + (frame - gray) * 1.28', '    frame = 255 * (frame / 255) ** 0.92', '    return np.clip(frame, 0, 255)', '', 'def blink(t):', '    for start in (10.6, 20.4):', '        d = t - start', '        if 0 <= d < 0.42:', '            return math.sin(d / 0.42 * math.pi) ** 1.5', '    return 0.0', '', 'def curve_y(points, xs):', '    px = [p[0] for p in points]', '    py = [p[1] for p in points]', '    ys = np.interp(xs, px, py)', '    kernel = np.ones(15) / 15', '    return np.convolve(np.pad(ys, 7, mode="edge"),', '                       kernel, mode="valid")', '', 'def sample(img, sx, sy):', '    h, w = img.shape[:2]', '    sx = np.clip(sx, 0, w - 1.001)', '    sy = np.clip(sy, 0, h - 1.001)', '    x0, y0 = sx.astype(int), sy.astype(int)', '    fx, fy = sx - x0, sy - y0', '    top = img[y0, x0] * (1 - fx) + img[y0, x0+1] * fx', '    bot = img[y0+1, x0] * (1 - fx) + img[y0+1, x0+1] * fx', '    return top * (1 - fy) + bot * fy', '', 'def warp_lid(frame, eye, lid):', '    # the real lid and lashes travel down together', '    xs, yu, yl = eye["xs"], eye["yu"], eye["yl"]', '    closed = yu + 0.93 * (yl - yu)', '    lead = yu + lid * (closed - yu)', '    yy, xx = np.mgrid[0:414, 0:736].astype(float)', '    yu_g = np.interp(xx, xs, yu)', '    lead_g = np.interp(xx, xs, lead)', '    src_y = yy.copy()', '    above = (yy >= yu_g - 2) & (yy <= lead_g)', '    src_y[above] = yu_g[above] - (lead_g - yy)[above]', '    return sample(frame, xx, src_y)', '', 'def move_gaze(frame, eye, dx, dy):', '    # iris and catchlight move as one piece', '    yy, xx = np.mgrid[0:414, 0:736].astype(float)', '    shifted = sample(frame, xx - dx, yy - dy)', '    alpha = sample(eye["iris_alpha"], xx - dx, yy - dy)', '    alpha = alpha * eye["open_alpha"]', '    return shifted * alpha + frame * (1 - alpha)', '', 'def smooth(u):', '    u = min(1.0, max(0.0, u))', '    return u * u * (3 - 2 * u)', '', 'def lid_at(t):', '    if t < 1.2:', '        return 1.0            # closed, downcast', '    if t < 4.2:', '        return 1.0 - smooth((t - 1.2) / 3.0)', '    if 15.0 < t < 16.0:', '        return 0.45 * math.sin((t - 15.0) * math.pi)', '    return blink(t)           # two natural blinks', '', 'def gaze_at(t):', '    # slow drift, never a toy-like dart', '    if t < 7.0:', '        return 0.55, 0.0      # into the camera', '    if t < 10.0:', '        u = smooth((t - 7.0) / 3.0)', '        return 0.55 + 0.60 * u, 0.05 * u', '    if t < 15.0:', '        u = smooth((t - 11.0) / 4.0)', '        return 1.15 - 1.70 * u, -0.50 * u', '    if t < 20.0:', '        u = smooth((t - 16.0) / 4.0)', '        return -0.55 + 1.10 * u, -0.50 + 0.50 * u', '    return 0.55, 0.0', '', 'def to_ascii(frame):', '    rows = round(COLS * BAND_H / BAND_W)', '    small = Image.fromarray(frame.astype(np.uint8))', '    small = small.resize((COLS, rows), Image.LANCZOS)', '    px = np.array(small).astype(np.float32)', '    lum = px @ np.array([0.299, 0.587, 0.114])', '    idx = (lum / 256 * len(RAMP)).astype(int)', '    return px, np.clip(idx, 0, len(RAMP) - 1)', '', 'if __name__ == "__main__":', '    render("eyes.jpg", "her_eyes_colour.mp4")']

# ---- eye geometry in photo coordinates (736x414) ----
EYES = [
    dict(upper=[(112,252),(150,215),(205,190),(265,188),(320,215),(352,262)],
         lower=[(112,252),(160,292),(220,303),(290,295),(352,262)],
         iris=(208,243), r=57, maxdx=13),
    dict(upper=[(530,250),(565,195),(625,162),(690,152),(736,172)],
         lower=[(530,250),(580,259),(650,259),(712,240),(736,224)],
         iris=(618,204), r=52, maxdx=11),
]

def _curve(pts, xs):
    px = np.array([p[0] for p in pts], float); py = np.array([p[1] for p in pts], float)
    # smooth interpolation through control points (cosine segments)
    ys = np.interp(xs, px, py)
    k = np.ones(15)/15
    ys = np.convolve(np.pad(ys, 7, mode='edge'), k, mode='valid')
    return ys

def _sample(img, sx, sy):
    h, w = img.shape[:2]
    sx = np.clip(sx, 0, w-1.001); sy = np.clip(sy, 0, h-1.001)
    x0 = sx.astype(int); y0 = sy.astype(int); fx = sx-x0; fy = sy-y0
    return (img[y0,x0]*(1-fx)[...,None]*(1-fy)[...,None] +
            img[y0,x0+1]*fx[...,None]*(1-fy)[...,None] +
            img[y0+1,x0]*(1-fx)[...,None]*fy[...,None] +
            img[y0+1,x0+1]*fx[...,None]*fy[...,None])

class Eyes:
    def __init__(self):
        raw = base64.b85decode(''.join(IMG_B85.split()))
        self.base = np.array(Image.open(io.BytesIO(raw)).convert('RGB')).astype(np.float32)
        self.h, self.w = self.base.shape[:2]
        for e in EYES:
            x0 = int(min(p[0] for p in e['upper']+e['lower'])); x1 = int(max(p[0] for p in e['upper']+e['lower']))
            xs = np.arange(x0, x1+1, dtype=float)
            e['xs'] = xs; e['yu'] = _curve(e['upper'], xs); e['yl'] = _curve(e['lower'], xs)
            yy, xx = np.mgrid[0:self.h, 0:self.w]
            yu_full = np.interp(xx[0], xs, e['yu'], left=999, right=999)
            yl_full = np.interp(xx[0], xs, e['yl'], left=-999, right=-999)
            opening = (yy >= yu_full[None,:]+2) & (yy <= yl_full[None,:]-1) & (xx>=x0) & (xx<=x1)
            e['opening'] = opening
            cx, cy = e['iris']; r = e['r']
            disk = (xx-cx)**2 + (yy-cy)**2 <= r*r
            lum = self.base.mean(axis=2)
            iris_mask = disk & (lum < 95)
            # fill highlight holes inside iris
            inner = (xx-cx)**2 + (yy-cy)**2 <= (r-14)**2
            iris_mask |= inner
            iris_mask &= opening | disk
            # keep only largest blob-ish: restrict to disk, drop eyeliner wing far left
            iris_mask &= (xx > cx-r-2)
            e['iris_mask'] = iris_mask
            # clean sclera: diffusion inpaint over iris area inside opening
            clean = self.base.copy()
            hole = opening & ((xx-cx)**2 + (yy-cy)**2 <= (r+4)**2)
            # seed hole with nearest sclera tone (right side sample)
            seed = self.base[int(cy), min(self.w-1, int(cx+r+28))]
            clean[hole] = seed
            for _ in range(260):
                avg = (np.roll(clean,1,0)+np.roll(clean,-1,0)+np.roll(clean,1,1)+np.roll(clean,-1,1))/4
                clean[hole] = avg[hole]
            # restore faint veins: add back high-freq from original sclera, dimmed
            clean = clean*0.94 + clean.mean(axis=2,keepdims=True)*0.06
            e['clean'] = clean
            # lid skin with lash streaks inpainted (for blink warp)
            lid = self.base.copy()
            yu_f = np.interp(np.arange(self.w), xs, e['yu'], left=999, right=999)
            band = (yy >= yu_f[None,:]-48) & (yy < yu_f[None,:]-3) & (xx>=xs[0]) & (xx<=xs[-1])
            dark = band & (lum < 85)
            blur = np.array(Image.fromarray(self.base.astype(np.uint8)).filter(ImageFilter.GaussianBlur(7))).astype(np.float32)
            grain = self.base - np.array(Image.fromarray(self.base.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32)
            lid[dark] = (blur + grain*0.55)[dark]
            e['lid_clean'] = lid
            # smooth warm skin colour for the closed/blinking lid: median of
            # the real skin above each eye (dark hair/lash pixels excluded),
            # smoothed across x so no dark streaks or black oval can appear.
            # Brightened + saturated so the lid reads clearly as skin colour
            # after the ASCII grade, not as a dark/black spot.
            cols = []
            for j, xv in enumerate(xs):
                xi = min(self.w-1, max(0, int(round(xv)))); top = int(round(e['yu'][j]))
                strip = self.base[max(0, top-44):max(1, top-14), xi]
                warm = strip[(strip.mean(axis=1) > 95) &
                             (strip[:, 0] > strip[:, 1]) &
                             (strip[:, 1] >= strip[:, 2])]
                cols.append(np.median(warm, axis=0) if len(warm) >= 3
                            else np.array([196.0, 142.0, 104.0], dtype=np.float32))
            skin = np.array(cols, dtype=np.float32)
            k = np.ones(41)/41
            skin = np.stack([np.convolve(np.pad(skin[:, c], 20, mode='edge'), k,
                                         mode='valid') for c in range(3)], axis=1)
            gray = skin.mean(axis=1, keepdims=True)
            skin = gray + (skin-gray)*1.14                 # a little more colour
            skin = skin*np.array([1.09, 1.05, 1.00], dtype=np.float32) + 7.0
            e['lid_skin'] = np.clip(skin, 0, 255)
            # feathered iris alpha
            er = Image.fromarray((iris_mask*255).astype(np.uint8)).filter(ImageFilter.MinFilter(5))
            a = er.filter(ImageFilter.GaussianBlur(1.1))
            e['iris_alpha'] = np.array(a).astype(np.float32)/255.0
            # opening alpha (clip shifted iris)
            oa = Image.fromarray((opening*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
            e['open_alpha'] = np.array(oa).astype(np.float32)/255.0

    def render_photo(self, gx, gy, blink):
        """gx,gy in -1..1 gaze; blink 0..1. Returns photo-size float array."""
        img = self.base.copy()
        for e in EYES:
            dx = gx * e['maxdx']; dy = gy * 7.0
            if abs(dx) > 0.2 or abs(dy) > 0.2:
                # clean sclera inside opening, paste shifted iris (eye region only)
                region = e['opening']
                img[region] = e['clean'][region]
                cx, cy = e['iris']; r = e['r'] + 18
                x0, x1 = max(0, int(cx-r)), min(self.w, int(cx+r))
                y0, y1 = max(0, int(cy-r)), min(self.h, int(cy+r))
                yy, xx = np.mgrid[y0:y1, x0:x1].astype(float)
                shifted = _sample(self.base, xx-dx, yy-dy)
                alpha = _sample(e['iris_alpha'][...,None], xx-dx, yy-dy)[...,0] * e['open_alpha'][y0:y1, x0:x1]
                m = alpha > 0.003
                sub = img[y0:y1, x0:x1]
                sub[m] = shifted[m]*alpha[m][:,None] + sub[m]*(1-alpha[m][:,None])
                img[y0:y1, x0:x1] = sub
        # blink / lid-follow warp (photo's own lid+lash pixels travel down)
        lid = max(blink, max(0.0, gy)*0.12 + abs(gx)*0.025)
        if lid > 0.004:
            out = img.copy()
            for e in EYES:
                xs = e['xs']; yu = e['yu']; yl = e['yl']
                # closed line follows lower-lid shape, slightly above it
                yc = yu + 0.995*(yl-yu)
                lead = yu + lid*(yc-yu)
                x0, x1 = int(xs[0]), min(int(xs[-1]), self.w-1)
                ytop = int(max(0, yu.min()-46)); ybot = int(min(self.h-1, yl.max()+4))
                yy, xx = np.mgrid[ytop:ybot+1, x0:x1+1].astype(float)
                yu_g = np.interp(xx, xs, yu); yl_g = np.interp(xx, xs, yl); lead_g = np.interp(xx, xs, lead)
                # horizontal falloff at corners
                span = xs[-1]-xs[0]
                fall = np.clip(np.minimum(xx-xs[0], xs[-1]-xx)/26.0, 0, 1)
                fall = fall*fall*(3-2*fall)
                eff_lead = yu_g + (lead_g-yu_g)*fall
                src_y = yy.copy()
                above = (yy >= yu_g-2) & (yy <= eff_lead)
                # lid skin stretched: leading edge samples the lash/eyeliner line,
                # above it samples real lid skin + lashes from just above the line
                src_y = np.where(above, yu_g - np.maximum(eff_lead-yy,0)*0.88, src_y)
                below = (yy > eff_lead) & (yy <= yl_g)
                denom = np.maximum(yl_g-eff_lead, 1.0)
                src_y = np.where(below, yu_g + (yy-eff_lead)/denom*(yl_g-yu_g), src_y)
                warped = _sample(img, xx, src_y)
                lid_warp = _sample(e['lid_clean'], xx, src_y)*0.985
                dist_lead = eff_lead - yy
                # clean lid skin right up to the lash line: the stretched
                # original near the lead carried a black iris/eyeliner dome
                # spot above the eye during blink - remove it, keep only a
                # thin natural lash line at the leading edge itself
                use_lid = above & (dist_lead > 2)
                blend = np.clip((dist_lead-2)/4.0,0,1)[...,None]
                warped = np.where(use_lid[...,None], lid_warp*blend + warped*(1-blend), warped)
                # fill the closing lid with smooth warm SKIN COLOUR (median
                # skin above the eye, brightened) so blink/closed lid is
                # clearly skin, never a black/dark spot or streaky oval;
                # only the thin lash line at the leading edge stays dark
                skin_cols = np.stack([np.interp(xx, xs, e['lid_skin'][:, c])
                                      for c in range(3)], axis=2)
                # gentle lid shading: slightly deeper near lash line/corners,
                # faint real-skin texture (blurred, so no dark streaks)
                tex = _sample(e['lid_clean'], xx, yu_g - 24 - np.maximum(dist_lead,0)*0.12)
                tex_f = np.clip(tex.mean(axis=2)/150.0, 0.93, 1.05)
                shade = ((0.90 + 0.13*np.clip(dist_lead/55.0, 0, 1)) *
                         (0.92 + 0.08*fall) * tex_f)[...,None]
                skin_fill = np.clip(skin_cols*shade, 0, 255)
                dark_spot = above & (dist_lead > 2.5) & (warped.mean(axis=2) < 125)
                warped = np.where(dark_spot[...,None], skin_fill, warped)
                fill_a = (above & (dist_lead > 2.5))[...,None] * np.clip((lid-0.08)/0.45,0,1) * 0.98
                warped = warped*(1-fill_a) + skin_fill*fill_a
                zone = (yy >= yu_g-2) & (yy <= yl_g)
                vfade = np.clip(np.minimum(yy-(yu_g-2), yl_g-yy)/9.0, 0, 1)
                vfade = vfade*vfade*(3-2*vfade)
                a = (zone*fall*vfade)[...,None]
                out[ytop:ybot+1, x0:x1+1] = warped*a + out[ytop:ybot+1, x0:x1+1]*(1-a)
            img = out
        return img


# ---- slow human timeline (reference motion) ----
def _smooth(u):
    u = min(1.0, max(0.0, u))
    return u*u*u*(u*(u*6-15)+10)  # quintic: softer starts/stops

def _blink(t):
    amt = 0.0
    for s in (10.6, 20.4):
        d = t - s
        if 0 <= d < 0.13:
            amt = max(amt, _smooth(d/0.13))
        elif 0.13 <= d < 0.18:
            amt = 1.0
        elif 0.18 <= d < 0.45:
            amt = max(amt, 1-_smooth((d-0.18)/0.27))
    return amt

def lid_at(t):
    if t < 3.0:
        return 1.0 - _smooth(t/3.0)   # closed frame 1, opens 0-3s
    if t >= 25.0:
        return 1.0
    return _blink(t)

def gaze_at(t):
    if t < 8.5:
        gx, gy = 0.55, 0.0            # to camera, micro gaze 3-8s
    elif t < 11.0:
        u = _smooth((t-8.5)/2.5); gx, gy = 0.55+0.60*u, 0.05*u
    elif t < 15.0:
        u = _smooth((t-11.0)/4.0); gx, gy = 1.15-1.70*u, 0.05-0.55*u
    elif t < 18.0:
        u = _smooth((t-15.0)/3.0); gx, gy = -0.55+1.10*u, -0.50+0.50*u
    else:
        gx, gy = 0.55, 0.0            # centre 15-25s
    gx += 0.012*math.sin(t*2.1) + 0.006*math.sin(t*5.3)
    gy += 0.010*math.sin(t*1.7+1.0)
    return gx, gy

# ---- dense colour ASCII ----
_glyphs = None
def _glyph_masks():
    global _glyphs
    if _glyphs is not None:
        return _glyphs
    masks = []
    for ch in RAMP:
        cell = Image.new("L", (12, 12), 0)
        d = ImageDraw.Draw(cell)
        if ch != " ":
            f = _font(13, bold=True, mono=True)
            tw = d.textlength(ch, font=f)
            d.text(((12-tw)/2, -1), ch, font=f, fill=255)
        cell = cell.filter(ImageFilter.MaxFilter(3))
        masks.append(np.power(np.array(cell.resize((6, 6), Image.LANCZOS), dtype=np.float32)/255.0, 0.62))
    _glyphs = np.stack(masks)
    return _glyphs

def ascii_band(photo):
    crop = photo[:, 20:716]
    # sharpen real skin/lash detail before sampling the finer grid
    base = Image.fromarray(np.clip(crop, 0, 255).astype(np.uint8))
    sharp = base.filter(ImageFilter.UnsharpMask(radius=2, percent=115, threshold=1))
    small = sharp.resize((COLS, ROWS), Image.LANCZOS)
    px = np.array(small).astype(np.float32)
    # reference grade: dark warm tan/brown skin, no pale cream highlights
    gray = px.mean(axis=2, keepdims=True)
    px = np.clip(gray + (px-gray)*0.74, 0, 255)
    x = np.clip(px/255.0, 0, 1)
    px = 255.0*np.power(x, 1.34) * 0.96
    # warm brown white-balance on coloured (skin) pixels
    sat = (px.max(axis=2, keepdims=True)-px.min(axis=2, keepdims=True))/255.0
    warm = np.clip(sat*3.0, 0, 1)
    px = px*(1-warm) + px*np.array([1.01, 0.95, 0.84], dtype=np.float32)*warm
    # pale blue-white tint on near-neutral bright pixels (sclera)
    lum0 = px.mean(axis=2, keepdims=True)
    neutral = np.clip(1.0-sat*4.0, 0, 1)*np.clip((lum0-70)/80.0, 0, 1)
    px = px*(1-neutral*0.55) + px*np.array([0.82, 0.94, 1.10], dtype=np.float32)*(neutral*0.55)
    px = np.clip(px, 0, 255)
    # keep the red bindi clearly red
    redness = np.clip((px[...,0]-px[...,1]-48)/60.0, 0, 1)
    px[...,0] = np.clip(px[...,0] + redness*46, 0, 255)
    px[...,1] = np.clip(px[...,1] - redness*14, 0, 255)
    lum = px @ np.array([0.299, 0.587, 0.114], dtype=np.float32)
    idx = np.clip((lum/256.0*len(RAMP)).astype(int), 0, len(RAMP)-1)
    glyph = _glyph_masks()[idx]                       # ROWS,COLS,6,6
    colour = np.clip(px, 0, 255)
    bg = np.array(BG, dtype=np.float32)
    cells = bg + glyph[..., None]*(colour[:, :, None, None, :]-bg)
    img = cells.transpose(0, 2, 1, 3, 4).reshape(ROWS*6, COLS*6, 3)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).resize((W, BAND_H), Image.LANCZOS)

# ---- VS Code panel with fast typing + auto-scroll ----
_font_cache = {}
def _font(size, bold=False, mono=False):
    key = (size, bold, mono)
    if key in _font_cache:
        return _font_cache[key]
    if mono:
        names = ["DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf",
                 "C:/Windows/Fonts/consola.ttf", "C:/Windows/Fonts/cour.ttf"]
    else:
        names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
                 "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"]
    for n in names:
        for base in ("/usr/share/fonts/truetype/dejavu/", ""):
            try:
                f = ImageFont.truetype(base+n, size)
                _font_cache[key] = f
                return f
            except Exception:
                pass
    return ImageFont.load_default()

KEYWORDS = {"import", "from", "def", "return", "for", "in", "if", "elif", "else", "and", "or", "not"}
def _draw_code_line(d, x, y, text, font):
    if text.lstrip().startswith("#"):
        d.text((x, y), text, font=font, fill=(106, 153, 85))
        return x + d.textlength(text, font=font)
    pos = 0
    for m in re.finditer(r'"[^"]*"|#[^"]*$|[A-Za-z_][A-Za-z_0-9]*|\d+\.?\d*|[^A-Za-z_0-9"]+', text):
        tok = m.group(0)
        if tok.startswith('"'):
            col = (206, 145, 120)
        elif tok.startswith("#"):
            col = (106, 153, 85)
        elif tok in KEYWORDS:
            col = (86, 156, 214)
        elif tok[0].isdigit():
            col = (181, 206, 168)
        elif tok[0].isalpha() or tok[0] == "_":
            col = (156, 220, 254)
        else:
            col = (212, 212, 212)
        d.text((x, y), tok, font=font, fill=col)
        x += d.textlength(tok, font=font)
    return x

_eyes = None
def draw(t):
    global _eyes
    if _eyes is None:
        _eyes = Eyes()
    frame = Image.new("RGB", (W, H), (3, 3, 10))
    d = ImageDraw.Draw(frame)
    # mac title bar (2.5%)
    d.rectangle([0, 0, W, 32], fill=(38, 38, 42))
    for i, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([14+i*24, 9, 28+i*24, 23], fill=col)
    # ASCII eyes band, edge to edge (35%)
    if (8.0 <= t < 8.4) or t >= 25.0:  # brief black flash ~8.2s; black end 25-26s
        d.rectangle([0, BAND_Y, W, BAND_Y+BAND_H], fill=(0, 0, 0))
    else:
        gx, gy = gaze_at(t)
        photo = _eyes.render_photo(gx, gy, lid_at(t))
        band_img = ascii_band(photo)
        frame.paste(band_img, (0, BAND_Y))
        d = ImageDraw.Draw(frame)
    # VS Code panel (44%)
    top = CODE_TOP
    d.rectangle([0, top, W, H], fill=(30, 30, 30))
    d.rectangle([0, top, W, top+30], fill=(37, 37, 38))
    d.text((12, top+6), "File   Edit   Selection   View   Go   Run", font=_font(15), fill=(204, 204, 204))
    title = "ascii_eyes.py - Visual Studio Code"
    d.text((W-12-d.textlength(title, font=_font(14)), top+7), title, font=_font(14), fill=(160, 160, 160))
    d.rectangle([0, top+30, 44, H-24], fill=(51, 51, 51))
    for i in range(5):
        d.rounded_rectangle([11, top+50+i*48, 33, top+72+i*48], 4, outline=(150, 150, 150), width=2)
    d.rectangle([44, top+30, 212, top+62], fill=(30, 30, 30))
    d.rectangle([44, top+30, 212, top+33], fill=(0, 122, 204))
    d.text((58, top+37), "ascii_eyes.py", font=_font(15), fill=(230, 230, 230))
    d.ellipse([192, top+43, 202, top+53], fill=(220, 220, 220))  # unsaved dot
    # typing character-by-character, ~4 lines/sec, auto-scroll
    total = sum(len(l)+1 for l in CODE_LINES)
    shown = int(min(total, max(0.0, t) * (total/24.8)))
    count, cur, cur_take = 0, 0, 0
    for i, line in enumerate(CODE_LINES):
        if shown <= count + len(line):
            cur, cur_take = i, max(0, shown-count)
            break
        count += len(line)+1
    else:
        cur, cur_take = len(CODE_LINES)-1, len(CODE_LINES[-1])
    first = max(0, min(cur-20, len(CODE_LINES)-21))
    mono = _font(17, mono=True); numf = _font(14, mono=True)
    y = top+72
    done_chars = sum(len(l)+1 for l in CODE_LINES[:first])
    for i in range(first, min(first+21, len(CODE_LINES))):
        line = CODE_LINES[i]
        take = len(line) if i < cur else (cur_take if i == cur else 0)
        if i == cur:
            d.rectangle([44, y-2, W, y+21], fill=(38, 42, 52))
        if i <= cur:
            d.text((86-d.textlength(str(i+1), font=numf), y+1), str(i+1), font=numf, fill=(110, 118, 129))
        endx = _draw_code_line(d, 98, y, line[:take], mono)
        if i == cur and int(t*2) % 2 == 0:
            d.rectangle([endx+2, y+1, endx+4, y+19], fill=(220, 220, 220))
        y += 22
    d.rectangle([0, H-24, W, H], fill=(0, 122, 204))
    d.text((10, H-20), "><   0   0        Python 3.15        UTF-8", font=_font(13), fill=(255, 255, 255))
    return frame

def main():
    import time
    import tkinter as tk
    from PIL import ImageTk

    root = tk.Tk()
    root.title("Her eyes (colour) - Python")
    root.configure(bg="black")
    # ~540x960 window (80% of screen height, never taller than 960)
    wh = min(960, int(root.winfo_screenheight() * 0.8))
    ww = int(wh * W / H)
    root.geometry(f"{ww}x{wh}")
    root.minsize(270, 480)

    canvas = tk.Canvas(root, bg="black", highlightthickness=0, bd=0)
    canvas.pack(fill="both", expand=True)
    item = canvas.create_image(ww // 2, wh // 2, anchor="center")

    state = {"start": time.monotonic(), "full": False, "photo": None}

    def replay(_event=None):
        state["start"] = time.monotonic()

    def toggle_full(_event=None):
        state["full"] = not state["full"]
        root.attributes("-fullscreen", state["full"])
        if not state["full"]:
            root.geometry(f"{ww}x{wh}")

    root.bind("<Escape>", lambda _e: root.destroy())
    root.bind("<KeyPress-r>", replay)
    root.bind("<KeyPress-R>", replay)
    root.bind("<KeyPress-f>", toggle_full)
    root.bind("<KeyPress-F>", toggle_full)
    root.focus_set()
    canvas.focus_set()

    def tick():
        if not root.winfo_exists():
            return
        cw = max(1, canvas.winfo_width())
        ch = max(1, canvas.winfo_height())
        elapsed = time.monotonic() - state["start"]
        if elapsed < 3.0:
            img = Image.new("RGB", (W, H), (0, 0, 0))   # black, auto-start soon
        else:
            img = draw((elapsed - 3.0) % DURATION)      # loops every 26s
        scale = min(cw / W, ch / H)
        size = (max(1, int(W * scale)), max(1, int(H * scale)))
        if img.size != size:
            img = img.resize(size, Image.LANCZOS)
        state["photo"] = ImageTk.PhotoImage(img)        # keep a reference
        canvas.itemconfig(item, image=state["photo"])
        canvas.coords(item, cw // 2, ch // 2)
        root.after(16, tick)

    tick()
    root.mainloop()

if __name__ == "__main__":
    main()
