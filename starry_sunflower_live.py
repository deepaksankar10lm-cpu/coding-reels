# Starry Night Sunflower - Python ASCII animation
# Run: python starry_sunflower_live.py
# No install needed (tkinter only). Keep the file name ending in .py
# Starts black, auto-starts after 3 seconds. F = fullscreen, R = replay, ESC = close.
import tkinter as tk
import math, random, time, zlib, base64

COLS, ROWS = 56, 70
DATA = """c-j?L1$121*1mIfT#`&?l1$v)-QC?M?yeJe*NJ;FnYg=K+f=DQOJ9-
F0)>``!)xLFK+B`#AJ#hSth=tAE#Kbz`(hjW`_^X@DqHTo!xsvxebb903o0m5mSkx=lx`vBT^`*tJi6YOSdeQPS)^UHggRE@*-
i{KUlrF>M8Ow_*F+^OA(jJ3(I>L32uxjC&V*s>MuDI=e|5TgiBAsiLiLhC%_LAR1Sb~)8f8H?g@8{hEwCE(Za`85K-
vtca8;&$J8ynqV6%2@x3X}3(RgsvY-lNKs*ld?!iRN&9`))D3Aug3+41!8k@TM0!1CcSU9VICZ%B|ZhsgS<n1xhCn{$gWVQ@I5N8
plB3QBt*6eB~sfTNXw+6sS==0Gw^AepD3k~WBxk4fP`u5f5(xBTvQz|>lH+QN)f^$O0m3{naQBt1d3Xwa$<=T-
*>^KmZKq6?VY2j|SCEv=N!G_D=B-Mh(u_eSme+g|(25nh62v+-
lqmQ6HGNC;}8>cv?G=Z7X`aVy)SYkSQ6vq_3RM0t0HvIkAk4Wk)Q)q_yaHq@q+q3lA^izRD>QVdf#=24}k;ZC7Zh;kSz>x*!_K`}
ejqENR^xP4Ue>9)be4*1@ddC6Qy^hg`Ur3fI~0n+|}VkD%W1_pJ&5&f`#3usq@3+x~kE>&-ipC873aJ%-
|S@7rU20xxV|8~pm<#q4;#X$%DSbRqfIiykAsYuMeh;EXiY!k)SaL3DeF||V|D!vq*aI#heQ`4I+YfDr2BdYmRjpFd?Aw-P`yn-j
p&<FJLaBl4+<8)9V6gJPt%lQC?`4&y%C;QpA&*Cmla2L1DJ9dN~<5ObV!2rb(ROX5nPB#q>=|Z^!xX^CMwFXESCpGLAtWT|;@L%0
_|GzWY*SEC)x~BNo9i68qzLyS*MmLJKH;d@0Lo((`vc458+e``D9Hvb+(=>@9=So%$pc$o-
jS}%{0hoe6Sv!hmnN2rKMWkH`#_6b57}2hX;#^DAPr_t92`a&`Rst#)0LX;sH!cM(ZPjm2@0^v6Z}TnN=4i>IIN2Z^+Z#5{M(oQ#
<ru`Z8j9?L<Hz98E_~K}*3#(CUiHT}!vDI;cypEc=LX@gCE)D|^5<3d^{vR%`H`5}NoM)Hj1iY<5GCPUEalxK;Z{Mj&Lz6lQ7m%l
wgn{H0#q#=QVJs}`%ta2Fxv`5be3TTVwz8MtVBZwAonKBI19Edg>1@ElWfqsRIhScyF#efdz8Jh!d=)%n&=}d`r}A8uv!#OAp)lq
4(cS~%<=%w1|+--h!vQ%&#j-f-Mp0d_Z^itw<KS$lHUqI5oX@rpkF-D`udvJ?UUr1<#zGL1DZntGoX#>-
y&|4L$FB0><cl=9HLqX(WV&INyij?Q41c?x{$1&K+sRdS>$8Mvt*}I#3UPXtiepPQT-
H@D<pWeKrAoBC>1cyCwR4za+ZQeXY4ws2=OC0i$aj&18FBhqR&;hIOQnVFcWmEg`;|LnM;u~)9ZWXPj4i?y`%N!3hj*mxex$<-
J`#`Df9P-M!&yn@$ydO{6+zxd|TYJS|X^85#B{NjH2s>(F_ww+K~i{JbCLR9p_lsAPv)xhjbEPyHeP*0iU-
)vde?XMmSU(<#<7gp@0$>VEY2Hk$^!4svifdg~5)spmQzY*$%ijK^hS_uTDTI43zT4X(xfct$<e}pqmCbR^Z~t^x768W(3>Yncu&
g`u48wpQq%%$H9wT=&yIh|9VgU;$zL%53DZkxXx_x+E-f$aTEBMF-rIV$*oRQ`xN73G0Sv7AuKxDt*0{*$MVHXITE$FNZbs}9Y-
B1L}3Axf)V>X%qU*cHBa6xBPc!FJur~%m<j17B6I^#H3)X9#N28j^8&yi6{i$|I99;MnW#%8Xjx238YB2L!cG-HNUvVgRLs)S#!k
_{?`6HcZ~pe2`nLdgu?@YwNBjGs^u-
g6KR$H%?<MPZj^Y~@>+rFogz#RnXFb6plVXxg@@b=*XJASJOq+B?Pae^s5^tV|=_R7Z8GvCH5HZH6IW}ro6EEB*)n3+_ea~t9ifc
trZg)*Wdn+q_lxi8r(sF~?Zh%}6svH8TMdCc05vu}#I{_7LF<Z~18#Xz0OSH^sz@rh%o>J`EE!z-&cDv-y_Z;88!?>8mT}%OgpWx
p<kp16n)i-
mT|E{V$zZ&8_B%s8NlRaw47TKr>d$z@Rofy1z9?7!~@$bPR#;8Uqc&l83ejKV7&$fxm6fDF~oXBM_X!c%mT75To<$Ce-
a@E>O#qpJ)J9mcf-A*{VAG>r=I^3<2(+61bV3Db|JSbt>rhmbXKa;n$leM|&w|EK5nFpP#fwV=9?v<@W-
o4w6uRqH8>z?Yx33xFD{XGr7okaf{!!A~#Pp<^{_6yWIx5zd*s9(D%HRASpH1kwZY2ZCuh^Y%m#bu%`50&=?RijAeS%lODkD=Y_<
2!-<lRizYv8&e_j!*90?fv{g<7W^1$FFR<PF^Y4yEK36wC!lO>+)gg-iBW19^g=gh`Ep>2g=sR?_5p!?w!!z?*xpTO?e0}0m0pH?
5I@pZuN3&%-
YV2M{R%JcX@k<d2xt}LVB?b{<%+lds*_~F_+M=Ppdy5yOvX&%S3}l%05fnxfC@_!Avr#F+#k33FcA_L<m#^vWeVY&y@!Xbvwm#gW
n$8^ljAH&EEA}*uQt4aQz_s(pll98~s_+i^|O>B^w9zTYF|zQwek1y_a{Ko2CKX98Pl2*1gGZ&aM7;O1Zef5*!o-
%`QN>E3jV+P=0JNvf?+pxprmb)w|Ju+z)>9z)bYcU#Iko8w&rq<yW=Zrq#Pmt=dDlBS>HySwEVn8cZ?Zl651=HU+3b2Hw8|h?<ma
IJFtx(&;)3uI&sR7<hBX@$YwCJbI=in+{d^CkiFgY~GYq-
J<Qpdi&vsdHbST$G&0f3Z6SARlX9le9(3IfD_vddbjbnx?bNj`{Ru8*KN(^v--A`GE&ny7}$=c3)y{FRR<0?k6V7ellt|8(u)Tk7
Y~g7xa;u6os8DgVb}2)a>YK9II5UC$;zFD!v+y+9%7w`Ih4^&lgYjfK>D(2`9#&;5u1N4x^KL0ez<o&_sd&R{FZRd#&u>=Kc?&sX
oq7~*+lIyAaH<Pzv(`<DA9S%LU@UtHU_)YsuqtHoSd7KjRKYxq{`FvtNe@G)|*$_n>YKDgkx~!2^87|#SK$SR*5xRO?zWkcVedZY
L4FN`u=v{Uk_YwABWhCPR9>7P_n0S!5zU1mm_xWYqsxGJ*p@HExOG+<ttnI)Av+H@A5D2h0mQC4xBV>ukmIli<Sk26C?Ij1Ky>rO
tV-~(P;(eDtV=dg|;eX3ILZLle$rMbc;vNy2JP(K5_ta$oHJswr^iVY|8aZ2W%E@om}sVnw-
#@xGm4WOyn)&e42siVd<hFX5qB=%t`#hG*4Kq*S{6Bc6j?znqVbudOg!9w*?p2FOf15!S4#{op7Ak^O-yjoY-
$UJ?puCHDUj@r(oZ1^vreUM(N>=s?F`@)tTDeefy>fmRla)C?4UC<HCo{D#z4&PgFY2hL45=hWAWLhi9i!m9xeo=1<MWF3TnGRpQ
(IW-kF&<#_LUv}luAvMAQDhn8+B)^E^jb^-1P5IaK69D#D?#dC$~V^<AkZc6rCRT7*JZq-Ch4XLy&K%qS(Zcj*cVdU&a*6c#n_Fn
nsVS!+wXl>tN@-%hz$a!!_uH!g=|7OSTVvKMucXqO*xlqeKlI~HX$Xm5-
o3I%@4qd+LDcpeKgf=acE!$&2{&CvkdgkJ`N&A+W;IeYV1`^VzkT(H4mf{>Lz_30bc@~!>gt!A>$~2fdjf)+@C5!{fLV&jgWX<8?
hY3wbXxTPYv5z)h2C7bhoHatyxX8z-
!YEeKfZxalZ|gWfaFDdTU$G$cnz<1<bLc#<W<Ge@x;j2Q97C!&MgkjYves0OO5^Ia%Dt(*t8G2E-w&TY>{+gi9vo8dIS*PsH6A-
v7`&dgdg#=@=01I@-hT!}3IL-V*diPBZpFFRLyl$im@a~MGck1nDO^X=C&9Q8T--1aJB&*eigqYtft@v^&1=Up7omh<LgFwbegH_
G1|p~Bi|6UQ8R?eYz}Z8GfnB@)?cm<Q*s*Ev;blL;4u7sLuCD_~T_H%CNVu1XXDk(MukIh`wqAdiyL|4ye9M3GvPb{6X8WGo?3vT
_3Ayb|zk9cFZL#+B#9`tR5IF|hm*dQGLDyO&bsCEvBDq(v!&~Gs21Rodh#v)FhJmO7Afg|L8<i@YgcC-
g*b!33IJICA7tsg!w*Y?4K*9u+Hf_*%sMNNp-@52Nu<ksx=P<A)-0VzRznr+duQ_zhtaZ-
2qenZkm}weEN?QmPEDS6b84sMP_MY2LoW?C*j@r1Q!9Ue&+X<LH)EPLCXxs^0I;-
8>>bP>%eCUK;wgo!XfHtK#uO=jR6i%E3k|x2BZYaDTCrbA}NuLB_N2!VZv`nEw<vcBG0*D_M8IOw^z$K31a+iR}0W^2Poj=K_-
M8-
Fa2Z~=A3N}wK8apEPhLHZ+q~vGcZFRzUEUJ=>#^)7TV@t<`9R%+;^Xo7(Ft0|EzO1%&6aJ;zC*XkV_MyTYRitr_@T%2kyiJ9#_UG
%-buv9^^W6B)4n4xs1FP80Rp;k(W5}r2oN^`c((z5?f=-
5Gy$ef0dZq!D4&=z2E>j5*~_@%t$z@kEPzB$Bm2b)=bU<`HCh(fZ6`_dbIFUVkt^q!JJ+-
37OaO3O!^MV9z3E&dQV5t#U=W$H?56$z2u(vxrdLqTlb~wci8zewAv%No=f_JhjL8^aQ32H^RC&@fz#-
||KOVA%$3NQt+Sf~y{28js}*#t5%;TCPVAA+ouwrU)QV?C%m?E3fg)taj6exv#Iy+@Y8V$igiD?jl^C2N0Fwkj)EJOBQ?fJu=zdk
xW*63U)pGhga`Rlj?=ZA~z^`{mvh5tO%7-K!M6^>iy18ejBy)5a&e_lyx)Hs3BYg3SNyn;s>6GWlI=Nt#-
EyeeeI%DPW|r5=E?%+i-DFj7So9xFUD-)pIHnbEOQw#niWg$$_CuGC`MV>o^+T44&D4-
qBuPL`8T$u>vBO~E1TJM7DA>Xk@BD*R?j$L5)~&v)dvEy3lbYwZQ@{VDQMTiR)p97#KNo8};?x~wO!d`nk8o1QK+SkqHwAB3#tv>
F`1b;ibw(rS;j8DN%jZE0ClMnvS(`^d<|4}5&~DqbC>>Ht?P6rkNXPLN@+U`cT`O2Q28zz~1`kJen~K&~OaxbJHhL#ka<f-
v;`rTk$6~;}9upxjyj#>l!Sp#%7@^W_(JqnP=il5uxt#Ochxr%(Zv6RP{4XD8zWSh8Dsx;~w9>}_n<{ebMCR^l!N#JrM=4}mMGWh
Ktcn4XLd3NeaBtCR+z42_tUYuVwQ?zPZYz9#-
+OeARkbOVCzOorgiW%DL2X#%AR%^Ky?j}<{nU8)h`Y4kv(@E3vYfnqIcar0cxF9iX@|eXj~VELxx+v}2N2XQs&uGu4bEK#Qf7dp`
GVorldBbfd|LMRcm4nQsN%c3QNMj!^XgFz&aVx!<^eXPkXJL7I)hJ`A_nyWe%**qGwfQ6`n4fx%c6f0@>Xc2n|`y0+9OvoH_u8o_
Y4OPiw>^1j_j*-
A2E~00NZMuPdngTkN0h16)d<2j~xcr+BU}`1Ol!4WyQc+IG_iP8glDcNSxpF9GNp8ImDv+alw3C@&uG31hQ9%1*>`EZ8cj%@4nym
_m>T?9=E=HRPx(LY0qzFeS8v!X3XF+<_TGIVy)Lv-
VT^L4}|o?g*#{vAMxt|{W_tz3Gu=OQq3{5@kp|8*0*oTasIsFU^8Q7$5wC}x^xn|af!EkIbh<%arUNV-Gph;pjG?2=lEvG@Ko|(m
q+&upq*_STWVA(1h`{BP`_KxlKJp~Du0g@&IbZ|k>qh8by2f^{?4VGpC6Te_^+CaZ|nc~IP>+h)*qjAe|0B&cBP_eya~!)#7eeFy
bY*u6Uv%L917sXDI{(Z@@#@4hmnK{e4>C@ybToY63chAI`%X(`aSv=)%p&(vpX?!yY91>8jg=$Cywoh58Os}%?A(ZxvLTVvsSG_c
FB@@?S^}GuSISLvuu@_CDd+O!qR3`nm2V?mnEy#aNH5Gv|%`9hEX_o?NY_X7Zq<_)LuNVeEmhoZ;$JL{c`4fGqGi`aC&d7Yp94&v
8^_AO}u&^mmmP5#{vH#oPQS-
+>K8b5HkLOH;}tVEZ&G7nP+vKXbG+<51hOAuPFB%s<*C3PHqGU_wsg5QrC`*hL80JPOS&GLZ>%fyOx<nOO)g(u`D4zYfigv-
mGnr8a<$1EF@&i$~LU)b*ve-tfBEEa>YU*VzOhp`0vNLzrASwzt39!_f5yMM?+sc7VaH14UZ=0kM&QkHuHyaMe+(M--T1Bf%GMri
n+t>XuAv^5Go+XjYt(OidSu`^`7>et=@dJx_fJ8`zn9y{&w=h9+0_4sMzE5UP)g%$XnTro?5l*TeTkCbQs!Ds+b3(NAcV~$gh)@x
9B*0YCpOso+DJKSSBWo1MyR`?fYhfyL!!QNYoG^YM^hv@%Q(+|9f8W->0pAJnR1HamSr&9o<{w?)7b+-
Q%^Zg7)dwmeD3$+&GfEA{wATtWdUaWM$k-E3yC=Glk@DAeoC!vsaJqt-
pFQaR0&BvkzKcJ#G8^(PaJck^RIGDSHuLdFnBLHFWVvi+`lrb)?(4M9!Q8;-+w-$&xTb=dH-rtebc2s1KcLcJ9emE>pQ(A|B|we8
YC^fL6F5B9=;NJwN`d@Z$5_pFZS$|ETf1$6d|KL&Y=whP<AH!H&hF_PlzYgM+b>vI3!a^`G{YF^41zfS4&DatcUWrZinbO81Gi2T
>cRUwkz5^25?UKI?e>V(kB(4ZZrb`}qg;(>IsIT24ugr$FI8oV||atrD|lz(gUCD1;Ixz?2y*f8DWTgq}XBRwE2r+4EgIl_{Ik@7
&EjyyZT1;5U1KixTnts)E7RKc5u6`J(jUQQWtWdq?+1b$a(~8wK3anRm95Y|WKXj0(X7005|I6G-
tUmNgG&%!3*8X#6moHVc#;<1$uNdQKOvE`9Tf;HSs@pFbb}{l)Z~ucm+dV*IC1+B*(~8pG%8x?NJvJRCm>i9Ai45jhKIE`nK0aPA
6LxDFL;)5<miC)aG+mO?j9*<IJO&hB_EoJ+Qz5^`3g)5o=9D?fRM_xg*5&rc&R9X5aZFTPLTWMt2<ZqwZED$huREiw<qP^PpBi9!
d`7NE>UBzG0aTE=BAq4{e-
@u^8cQ$R_!V)vEVn=8LQZu|DL`R|?#y?!zM`rq?^yqNg+<H3zP8}{ReSk)<(y8@=pKv_#r)&eR@diFA0x{c&4!l|=B@e!SWL%n9w
vc8*;zs4wAjUVqOrBCaYjAnPV^e(rbT&n&1^V&Bbm0j8^zjvEoKUMADBXs9at0t9^U;u|w5d<ZR$&(qfBsxn(0%6`ZBEn~~5SKEG
<}BcnrX|vb#ge)ht>;r$#$P^e`uQ`#FQ4}Q_u0s=Pda}2a{AS$0|TckvTcW0$|Rv+8E(H#YB<0bt|7cFsC*w4xtzX&l<qMqx6#sF
PRYDwXi{ZU_2I3_>Fr)W{`lFAwqG6=-8rv+cBksvwNAlaZ%}JTxv)X2Y|yi+)pK-
{s$+wLFfo=Q1R)4UqA_K~*vcrkA4!`MscF$fz{>ZC=~F<=KSTw{+9Wlfc3)Y0@!{xyo({hHV)EA))BpWK@ajv!&h7b{!(G|RHLzq
KX}Lk^yaDj`fucQJ{wiF)j}&c**KEnuu6M2TGX-NkTN9^8{GT58zk1s9<wO3DkNK}2@wWHtI%ivl*L%YSYx=c9nSyZ!Z^^$)kT*4
L<n2pkX;B$c2#TjO<uM|KA|``kWKQucv1lF6T}AR&2~~Ue)Coe~5-D#Uh!>#Q%cesolUJ9n-
5USq6XDCJ1HXL2|M~;|_>CR=kz=fEkI-
?8+Hpm<dt0x2S+{c?$lnHdhtX3rxzjD3EBt>yX#VJK>!s^MpMEU(@q^Zn?(o0;sQdl%>`q~=Q|*|0^PorXf>+m+dFz~Om#}84HaI
s!T8;xlc$x$U!7vn0pir3*fTJ?Cs2npp{usS+7ihi5=z51%y#wTL!c|9b<~*FgMyfm#<<WQc(#YBF-
A9}EAI`1bm~B1VHXS?!s;&VwHw*?hGv@lM7TP=4N}1Ig;!XP+9qT(MCA*vHPw!OhoKG&_TrJ$#*xYGYTr8YfuP^K^GH#jj?piFJo
3-
RGdUegk2xctXgq|hkJ~qk#Kmh=ZA)`$emxlomBZ*_0u6XNsl2r=gU&|ZkcXY@4_79QUuOkJU)apa1WD82071b|Xu#Qw8Nwys*bRM
NH@24(p$oHRMeRs_#E}IXp#SC?vZ$-SgU2yljD0943yL+{8u6|*w^8V$5cdpg(rn~c3SB;ui-
P=a|+Xph{gwA~nDs2bBb9+I<3yQ@fnk5tL>_L{LD@9%dLd5`Bjx1#)CTB)r$kF62NCpuE-#T3SA{x{JhqOZRBMu!S(S2<h)6-
hj<K&`sr2GW_r=_gJ`KwU+3?X}tUcJxhIH5EiyG$J9@9rPIw|VVq+sbO@2S<KQ)0JcErJFn15AM`ozEb<_R{rsBZpzeT_}EnO^ho
&Nj7GzX)$lfVa@M0bk76HfnpJ1pG^$rSuHLxn(>x-sr~&|xq?`^-
&X&Q}!zeN&aW$fDAnexwc{Pd}ESNY3MRwsb=iu;etm#C&dc|XKrDk<3p{HK9b{?p`0u^t;sgwT*z0xD2!4ps6LCMbM2lx9vdN4J=
+VI((>OA3~Vb7L!_kQr~UhSeVj6X4WFgZV$;n_B1)4f=^Fu+@1ac&vrgyo8vd9&ozL^;I)Bmj^CFa?^f8^_*9LeZE&l%z7`$utf|
lqZnnaF`4zZjSmigMsb1$i9E{QS<;VV-
}Y>1*J_&1T>A*JI@RUxc9Dwk1ZulPEhk_LEbi)x2!UBmAf#%uvyZ&IdtzN>+@U1UPFsc{et4zA&t5jTHdT)<3ilTl5*>|^U!v1-
=ci#fO_SMT-&bS!f94nK1I<UU|J#o9Y*CaaRY>A1fvRwqyr9NA&8`yj0F+Tgb7RnRRbYu;BX44Q7UGck9gF8(L-
R~DiqxhhIfJyJy7Ztk~l{6sFt)$_KgTs$nKY_-
L>i87IiRO`W&1+@75<s8)*n0nc|L3)XlV5_irh;u6hkjTXxKAcI~)Ktjkp|8dObIFO0f%PAlb(2M^DOj!dBCJ7kk!P}UuEZ$jBFh
>|bfr5rLzWw6wA^vyx05k{3Kh#3(S-
C)aD)HV~QSz=1wpo9zLP=Z=z!y$YiVG@@pfFpY#uX@0z6^b5&lgHSxU0|?Cq%3I`4JP&08`MpPj;x!tECSpK`RaMg!M(_t&C-
=6QS*_kUe~T)a2woUS1-
__YV^%anbv`%d_n0%NzO>4T*pcCe4RmN5g_XT8^<HTd`LMEQj0*W3m}d+NKishaTt{bNm?LD53<U{?DCM{c1X+?QRkwDDUekjs2d
Mh<$_5<(5nF!sfqAzII<7)sDpABp|Ca}r~@C=O7XA5S>;i!5;YPl-
1=98`{%?`hLAA6M8%4J<DzE%kaGP3vvh{tyiN@&LKW>`abrL}3}=u6s)qokF$B*-)3{={h*+AAKh7iz@oz)a!(o*$z@-
M!O+py95GaEXH2|^&j^hRTHle-^s8K8^?gWZEBSz_vWdUZ-gVn>q@IJ_+7ILq}0$RX;4$!U$32wzAM9QKW@os><>j+lah)p42Swc
66aZD=mtL9s`PBM8jxTGm^@}No6qILhS_2{mgtq(!W7}X3%EOQWR9&DB^N*1CQh0}?Ltny+1cGR~Sl@CDF!ePTS)VB$=EkTUaVdE
s6j2oojhnQzzk^Kb6BD}I6UeO<Bx?@_=uw_1KQ;0a00ahijZ9YyT2Ip9bM0BCL(V$-
o7E()Auq3M3Am*8{c?M!zL~|@5$Bls8A)Ib1sK$kLqX?GC>e+k+{vo4&hndz1D_8>*Q=EPVWM2%aN8uELL;?`<YJj+dP)IjmT}Uz
t5RdKzjI)8@UMQ>&@vI{_mJ+QqVUu*CM+4P13DNQa%<~YI6J9L@(}^Ovm9oQY$iYppNfM?VVdx$sWfnoSNFxW-6D<-
+5^8wwBC@8VXmAoqWV}H<rX7X1&VjXK5tAI$tB&Zv!}McOl@OwWFImcpY!Zg*hvFFqn3y%F6pmUK5Y01Dm2gBqMdTf#7ms*Vp$<H
pGS|{4)Ua%l64pkK?;!;?V^KqJ#u8>4k7!5x#wBZ++hK~fX5P_krwqJV3c)neI4r~1*~>0Gj-
=yF6w?R|^|5mEQHv^5&FY~zrjS?~;v7YembSE>k&K=Z*&vRp7mi6<pi<Td+X|(sV<a`0rjMuvfr|csm^Dl`CP-Ri%0ZZB6i6||OF
7Uqf+#AUc;h6Z7MGwN3b~Y`p0$W)V_;FSai!2WFxfIH%QU-1B1-^-4kD5^7{{Jy5CLnrkr-
+=t{zHWaTEhrlC+MZb%?BExQ0hGL)!sQk>Hrw%bVD8j2#@@T`S{E3@i=B&7C=}ksL);Ib}tHk~dM_9nZFbQAH4z0zpXtWP*4V5HA
m+Y!X8eKv)1E2GjL%WGx)3%Fytj%UKXOmUx{=l5vcBM2SeCp<WG$e>2IuLN>AvQVxf75(yTmWXDvJbu!){5^oZVH;JaGSkgFpcsW
A}Eh7mzWdcJsH$<mBMk(0Ykj+sfGNfpd93n*=KqZ{D#C9_1A^xV`G2GC^=*&nP4QmscstZvqh-1!`P<28mng~UWKv#!hX&g=xhS-
WqItV6-;5i`3gb`^`s0lO`2xQ?&>KM}mk+ah=wno&0P?I!RmrGRllZ$I4sJe=q`Z72wcoFeYHzivI(`>^D3~2(1P8DOJFiN2?a4-
o#S^cT1ck9^sLHhDaN+^jzB#>bO-
C2XIE++v<>lv!Dc>W4Sfr`;ia+1m#9b834O>3&G6+kv4GR;Yn<^*wL6l3ElsuT$WB3(;#hr+fXF-
;M?B2`j@ETMtXH7V*IsHBmmiiVqoe!4wJo~;THb>)5Y<o(iEnuaVn1w}(6wz@7$QG>>0k>s=qiUtz$Y9yKjiV|=TQB{fUY@?)X<7
DDyr|)2?WMM&Pu_a_><*gj9)`-_cD<YE06fp^wwz0Uf4oHz!k!F2Zfqzzy4n%R>jFibNa{|Ym&NcyHc>q!)h?~*bMl_b5n5-
#H+EiT5K-J7n$;RE#&?L!KT~bcV#az8Q-u$pZ&&k%DZQ^AbS7^@7Q#N+Q@HBY?V}^`^guJ3^NOE#XPI*a;a!9@yOG-
{#n;@r|5~4MdqpV_XIu}Q6kCsxfu#(l(W-F^Ho0vGcnd+PBAOxyN6OkxlB#JmwMv=mjds2gc*#-
a62L9F#k3@*|gh`BqGhFml?6p;lHMGU$ObARhhKz=!vK}U>B&(q>Z|V}}rhm1V=H+IKm(n6gX;S3%+3H3T(rTW1va1PVNp>87C`A
=xi@+wYr_VHUck=TMNr>QtRm!_WOBp*$$|-
X+wA8FEZK7gpctPP=5h7}bz<3BmF^tSs*JrD!6YxYaaW;WSCekEW3Tl$_s$aKYKk(5{>+!F;;EQ44e|^x)4(O{|^rtrLyH;#2j$Y
%%in5VbRg{&MRUom|a6~qdrOHq?V5k_-Im!%aS(=m#oukB1H&fKNaCSB~F*7EK%VGpE8eKv{!yw6unQg}ocQ?xL*2?hF3v*CFY0^
@13M$4X`knz=UO`G04j7REBLoB`h;}@lOrg<15E6Y(BvPpiNof@gc~$KnJJ3(6@z3~#yFBu<I_%pfSY+_?ChRPa^1K%MvmgGm2l~
H$_(cohVL5F$npy8B#t)(=Im<-&7+9Ja%9-
1$IXW47dg{5js@d5pSli3nI;vS&b94<j>N*Hrj^`y??kk_|%C7TfWIIV@xJ%+N2}vnwaki|OtUAX%S}mzmTGtW)aH2(%kW$dl#^W
&p9wQNn6q-0qT3${@-cd{JatY&p9red<^t@C|n9cs62LDY9{(dp3BVBGWpZ#SG{7ozRpb-
6{1^vDSdBcbQ*N^<xiGJURJ}e^K&ByO$(X0HWOzkW+OfA^jMn(bN?h)>`0nQfwE>>PPD#k`kO=Gr!wS<a3SwdM_$6Q=qi_DP3QyB
n=B6ymNPqJo7k5P0wQ(9U@Ur#|xTT)JiA|VX`AOJIDBxvcjjQLp7`^9iiDknQy=e-
Kbtzz<5t>~?C(ovE4WTxc9ddgxhYa^HWUOjcAQ2d=r@~2hEiw5+YcJ!xC=y@~tc@6fm4f(nn{;U#tub6lxi&*W=3UJYFkC6=wwF(
Zg8p)B@@bKV>3PfH-R!NP@U~5`f%4w>?AVj7z=wjkTA{h_DFoaTBvJ!GC3<W(hN1Gw39Bd|Ip+ro!m*@$iJ}f4D-
++EugPm83)u*bY#OP*3sV)^rf7yz?96-
M7L7!JcAJh<^wv#?8L2s2(24f@y8SJNZ*q4>?$K~jwV*K4Q>H{9}dM@!rGxDYn{;UFhQicDf5%;tT8{mrj+N(G@n+64#Da*-
7$!mZ_7Kz4|)zG6WX=8L5h`<0~Dgctj*@`kOF=Zx+DIuL;MIYzVgfWaedE_ta(3frC&#my|N@OdO+Q5~1UI~BFLP?A^FN#zZ6mY(
)hv%GWzcwI~8B&>{ikC_mcaqWfd00oL{8lA<Ay;xRUZOWnYCngzk;h!lV7%W%x|&J8UrM-KM7dvvf7*!uPb>7FX6R`JaxI_ysF?J
xGSWRBE!~FD9e{ton%)v3k>@I9qCoT16Svh6Yw)7o$R$0iCO+h$uiB8;9ncRA&@b)K&rOghO%KZOU)3V##iYJu_M;-
=4v*>Wt?%KcJ({m5dh?rH=-ncUd!Pk3RMXd6qaj(LK3VZ;J>ioK=wIdJ=wPjg5WU(Y*;jq|-
#Tz_+i+hsVofoez9hMi%855BsJ9A;Ps-
7+>)@vqq8<Ib3VBur|K5)OwH^O?5$=Zy;M)em^Li1&u^*c7AD81FmXq$3ktfo`HnM3~@`?9&#HT#yQ86k=U|cC6epLZI<$*oP(v`
_7VG#zw!G=ZAsu97O9Vwh;p6qBQ=eUHGA11Ppvs@tFnaFuiM7_gB|HUIl1gQu6soia$eNu+>n$zYTNiSP~!+bG87VC8<{IU}It{z
#*mbjZk_@W+vD+T|e9QwWy64~?bM)X+?@?kmtc^&#g6Z}B|EP8akh$Kj5UMXd47K-
;LGh+kg>XMZQQ>4ncoY8b<YZ9j^L1r$O86B(<8fD_(XHl7?)te;KlP;STso@%ECCrokqYl{1r0*4p|IP=#sYmXWQg(C1I>OkY0cx
>9n%}k)w<7TgYLfLvVqcU%D;eSs8)-
X1)FuP^AGJVVx?Fm^@kyEFS&k@BQrEI6pVi^t$t67G;h(mUp76kX#e}XzsjV#Pzv>CUw8QU4V?UO_U$@{BL)Glu^dm#HR`XcjwLq
71DG@;$0TCvFJ{kd$W-;ML-*r(h`f-1?<NiB{%oT84-
1RD=IJ{`3UpmnNTk?Z=<a()usheRmS2sAs*xX)wF<0_+EBGW6`k?^#wiC<@SH4=p{45<h4kcc+0ktvm-
D%3d)&XN_l7ar(%X!S91j*Yx@|6ryVW`|mKD{Mg);+*DBuM>osn`eUh!;nu%a-
zMJy;y2?CGuH<*j$MlJP?saGptW^EdBKR=Ar_a(30bS1<Xh6}cBi+;=8Eh=#vuBl>%3YuK0=yO{3fOZ;2|{ZxmP2TNJG>AD7(Svu
;K$13gdB!&}MXNBTBd6H>?s-C`jNfA0XD#Y)V&;{wNv{04WFv*E%@tQcLFPjO!H{f2jp@I}<OptO-gmkEnvX`H(UywmykoI~3^Y=
=ez?JktD)M;=>f$as!qm=FKOtQ6ay}y~R3$4y^-VMGhZ4xo&-
CRW@dXd+G?QqumpSkxeOr&k25ab8>*j>01_$btCMYKctJ!*)ID6|G+UxEYu)ZxsUZg=^m7)c~N;2l=j#ip(o;r5EhK`O}UOw7hLH
eO#Mxg=f_HNoG3F^Ps;@b2npJ$?%iy4A+nI9VPA6HYBvRQtf+J1g&g`u*GiDDlY5#BAP7I0Mp1N3^+lti4x%TwFLS=Y_S;7J|%Nh
VTd%#by)xLU(}-45>tljhyX&kE7!^#pZu-P8c}PqGPv$s7lN1Cftr&L-
wAMlK%uPs>T&w)6}g)(0{0dqq?e7ZY7u0~1#>8&7>#9VuG}bu$+OUq53fXFW$(-
P8#6|1_YV6~JGXpdXbGF8aWqi{T%O;frqYW+pY%Pu0TB$lk*wDooQm*tjoM?&nVIq7%6203TQ2`EfEHp1KdpN%vE+Jbflv#Zb#Y<
0y}M!G~Wqqu+H9XH(d+CdM(onw<eGGc#3gjG>*Yp|OLBnVVroxW@BbtkX)Y)P(hZ6#8BPS<Ave#nez-L)XmNP{&T+-
(P1ZQ{w9~{8$vzz)H{F(<C}jdn#S(b}{waChTDnzEp?SWl8(C3_j<HxwvSWJL)>P8~KEo4Q9%V%=;o6KJ-KPe6Uv)(2H8k&Q4d5B
7M<<I}E|AnwpW+j7&|GIukgFUh*cEdWJ4mI+prowz@1O6{fPXslAbbxwej(hLwjwc(C4w`Q*pR$h|21e@npr5J?$hD@8LScYDn=U
sXjLi@i+NP6$?H!g!cRakSG=H#gF=*4MT&+|QTzt`Z)xp!sOAlXWE@r6Lc@$hOvMPVRcM88SC=sZUFZ|JMjlJCf22nNdnifgADHM
#SG)+uKonAYA;18tnf8@@?#A"""
raw = zlib.decompress(base64.b85decode("".join(DATA.split())))
CHARS = " .:-=+*#%@"
cells = []
for r in range(ROWS):
    for c in range(COLS):
        i = (r * COLS + c) * 3
        R, G, B = raw[i], raw[i+1], raw[i+2]
        lum = (R + G + B) / 765
        ch = CHARS[min(len(CHARS)-1, int(lum * len(CHARS)))]
        col = "#%02x%02x%02x" % (min(255,int(R*1.35+18)), min(255,int(G*1.35+18)), min(255,int(B*1.35+18)))
        thr = (1 - r/ROWS) * 0.55 + random.random() * 0.45
        cells.append((c, r, ch, col, thr))
mx = max(x[4] for x in cells); mn = min(x[4] for x in cells)
cells = [(c,r,ch,col,(t-mn)/(mx-mn)) for c,r,ch,col,t in cells]
stars = [(random.uniform(0,COLS), random.uniform(0,ROWS*0.5), random.uniform(0,6.28)) for _ in range(90)]

class App:
    def __init__(self, root):
        self.root = root
        root.title("Starry Night Sunflower - Python")
        root.configure(bg="black")
        sh = root.winfo_screenheight()
        self.h = int(sh * 0.9); self.w = int(self.h * COLS / (ROWS * 1.25))
        root.geometry(f"{self.w}x{self.h}+{(root.winfo_screenwidth()-self.w)//2}+{(sh-self.h)//2}")
        self.cv = tk.Canvas(root, bg="black", highlightthickness=0)
        self.cv.pack(fill="both", expand=True)
        root.bind("<Escape>", lambda e: root.destroy())
        root.bind("f", lambda e: root.attributes("-fullscreen", not root.attributes("-fullscreen")))
        root.bind("r", lambda e: self.start())
        self.items = []; self.spark = []
        self.start()
    def start(self):
        self.cv.delete("all"); self.items = []; self.spark = []
        self.t0 = time.time() + 3
        self.tick()
    def tick(self):
        w = self.cv.winfo_width() or self.w; h = self.cv.winfo_height() or self.h
        cw, chh = w / COLS, h / ROWS
        fs = max(6, int(chh * 1.05))
        t = time.time() - self.t0
        if not self.items and t > -3:
            for (c, r, ch, col, thr) in cells:
                if ch == " ":
                    self.items.append(None); continue
                it = self.cv.create_text((c+0.5)*cw, (r+0.5)*chh, text=ch, fill=col,
                                         font=("Consolas", fs, "bold"), state="hidden")
                self.items.append(it)
            for (x, y, ph) in stars:
                it = self.cv.create_oval(x*cw-2, y*chh-2, x*cw+2, y*chh+2,
                                         fill="#fff0b4", outline="", state="hidden")
                self.spark.append((it, ph))
        if t >= 0:
            p = min(1.0, t / 5.0)
            for it, (c, r, ch, col, thr) in zip(self.items, cells):
                if it is not None and p >= thr:
                    self.cv.itemconfigure(it, state="normal")
            if p >= 1.0:
                for it, ph in self.spark:
                    on = math.sin(time.time()*3 + ph) > 0.3
                    self.cv.itemconfigure(it, state="normal" if on else "hidden")
        self.root.after(50, self.tick)

root = tk.Tk()
App(root)
root.mainloop()
