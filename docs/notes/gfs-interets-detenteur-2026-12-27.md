# Intérêts du budget dus aux caisses d'assurance sociale / à la NIB : montants dans le Bayan Maly

Note du 2026-12-27 (suite de `gfs-interets-2026-12-27.md`). Lecture seule du corpus ; extractions dans /tmp/gfsint/. « PDF p. » = rang dans le fichier ; « folio » = numéro imprimé (décalage constant : 6 pour 2010-11 et 2011-12 manshurat, 8 pour 2012-13).

## Conclusion

**PARTIEL.** Le MoF publie le montant des intérêts versés aux caisses de pension (« فوائد صكوك صناديق المعاشات »), mais **aucun montant d'intérêts versés à la NIB** n'est donné. Pour 2008/09 : rien. Pour 2009/10 et 2010/11 le montant est lu dans la couche texte seulement (**a_verifier** : les pages du PDF 2010-11 et 2011-12-manshurat ne se rendent pas sur image, polices non intégrées). Le montant est **vérifié sur image pour 2011/12 (16 179) et 2012/13 (17 600)**, hors de la fenêtre demandée.

Conséquence pour la question de départ : les intérêts aux caisses (≈ 16,1 Md EGP) sont **supérieurs** à l'écart GFS/budget (8,0-9,5 Md). Le montant ne « explique » donc pas l'écart un pour un : l'élimination est au mieux partielle (portion détenue par des unités consolidées, ou traitement différent d'une partie des intérêts). L'écart ne se réduit pas aux seules caisses : à rapprocher avec prudence.

## Chiffres (millions EGP, sauf mention)

| Exercice | Montant | Libellé arabe exact | Source, PDF p. (folio) | Statut |
|---|---|---|---|---|
| 2009/10 (« المتوقع ») | 16 100 | `فوائد صكوك صناديق المعاشات` | mof-bayan-maly-2010-11-ar.pdf, p. 110 (104), tableau 17 « الفوائد », ligne « فوائد المحلية » ; croissance 0,0 %, variation 0 | a_verifier (texte seul ; image illisible) |
| 2010/11 (projet) | 16 100 | idem | idem | a_verifier (idem) |
| 2009/10 (budget) | 15 912 | `تقرير فوائد على أموال صناديق المعاشات المستخدمة فى تمويل الاستثمارات الحكومية` | mof-bayan-maly-2010-11-ar.pdf, p. 78 (72), tableau 7 « اعتمادات البعد الإجتماعى » | a_verifier (texte seul) |
| 2010/11 (projet) | 16 100 | idem | idem, p. 78 (72) | a_verifier |
| 2010/11 | « نحو ١٦,١ مليار جنيه » | `الفوائد التى تدفع لصناديق المعاشات كعائد على استثمار أموالها لدى الخزانة العامة حيث تقدر هذه الفوائد بنحو ١٦,١ مليار جنيه` | idem, p. 79 (73), commentaire | a_verifier (texte seul) |
| 2010/11 (« المتوقع ») | 16 179 | `فوائد صكوك صناديق المعاشات` | mof-bayan-maly-2011-12-manshurat-ar.pdf, p. 164 (158), tableau 28 ; part 18,7 % | a_verifier (image illisible) |
| 2011/12 | 16 179 | idem | idem (budget) ; **confirmé sur image** par mof-bayan-maly-2012-13-ar.pdf, p. 65 (57), tableau 14, colonne « الموازنة المعدلة 2011/2012 », part 15,4 % | **verifie sur image** |
| 2012/13 (projet) | 17 600 | `فوائد صكوك صناديق المعاشات` | mof-bayan-maly-2012-13-ar.pdf, p. 65 (57) ; variation 1 421 (+8,8 %) | **verifie sur image** |

Contrôle : 17 600 − 16 179 = 1 421 ✓. Dans le même tableau 17 (2010-11), les lignes « فوائد الدين العام الخارجى » (3 586 → 3 899, variation 313) vérifient la lecture des colonnes (3 899 − 3 586 = 313).
Les « فوائد صكوك صناديق المعاشات » sont nulles avant 2009/10 dans cette série (ligne 2008/09 absente du tableau 17 de 2010-11 ; la ligne « 0,0 | 0 » du tableau est la croissance 2009/10→2010/11, pas 2008/09). Aucun tableau lu ne donne 2008/09.

Texte 2012-13 : p. 66 (58) : `الفوائد على القروض الاستثمارية توجه فى معظمها لصناديق المعاشات والبالغ قدرها ١٧،٦٠٠ مليون جنيه` ; sukuk de 204,0 Md EGP émis au profit des deux caisses ; `طرف بنك الاستثمار القومي` : 64 Md (stock, p. 67 (59)), total dû aux caisses 445,0 Md (stock, pas intérêts ; texte seul). Mécanisme : `نقل الجانب الأكبر من التزامات بنك الاستثمار القومى لصناديق التأمين والمعاشات إلى الخزانة العامة` (aussi 2010-11 p. 112, 2011-12 p. 166).

## NIB
Mots-clés « بنك الاستثمار » croisés avec « فوائد » dans les trois fichiers : seules occurrences = ce passage de transfert d'engagements (stock, pas flux). Aucune ligne « intérêts à la NIB » dans les tableaux « الفوائد » : la NIB est absente de la ventilation (lignes : BCE, bons du Trésor, obligations, recapitalisation des banques, couverture du découvert, sukuk des caisses, obligations locales, divers). Les intérêts sur la dette envers la NIB peuvent être inclus dans « فوائد أخرى متنوعة » (2010/11 : 3 876 ; 2009/10 : 2 275 ; texte seul), **hypothèse non établie**.

## Reports / lacunes
- Image 2010-11 p. 110, 78 et 2011-12 p. 164 : chiffres arabes non rendus (poppler, mutool, gs) ; ouvrir à la main ou chercher une autre copie (Wayback) pour passer à `verifie`.
- 2008/09 non couvert : lire le Bayan 2009/10 (exercice 2008/09 « فعلى ») ; URL à capturer non cherchée ici (recherche web non faite, budget).
- Pas de part « NIB » : piste = *Financial Statement 2009/10* (tableau de la dette intérieure par détenteur) ou le rapport FMI 2024/005 (non lu).

## Addendum (session principale, 2026-12-27)

Image de mof-bayan-maly-2012-13-ar.pdf p. 65 (folio 57, tableau 14 « الفوائد ») relue : 16 179 (الموازنة المعدلة 2011/2012) et
17 600 (مشروع موازنة 2012/2013) confirmés. Ce sont des montants **budgétés** (budget révisé, projet), pas des réalisations ;
le réalisé est à chercher dans les comptes définitifs. Sur la comparaison avec l'écart GFS : S13 ajoute aussi les dépenses
propres de la NIB (intérêts sur certificats d'épargne et dépôts), si bien que l'écart net S1311B − S13 (8,0-9,5 Md) n'est pas
le montant éliminé ; un montant éliminé de l'ordre de 16 Md n'est donc pas contradictoire. Rien de publiable sur le montant
éliminé ; on peut publier, avec la clé du البيان المالي, la ligne « intérêts des titres des caisses de pension » telle quelle.

## Suite (2026-12-27, soir) — réalisé du compte définitif

- **Compte définitif 2010/11** (corpus `mof/mof-compte-definitif-2010-11-ar.pdf`, manshurat node/11055, déjà au corpus),
  p. PDF 48 (folio 19), tableau « التقسيم الاقتصادي — الاستخدامات », **lu sur image** par la session principale, ligne
  21320201 « فوائد قروض تمويل الاستثمارات » (sous « لوحدات الحكومة العامة ») : prévu 2010/11 16 099 817 000 ; révisé
  16 178 922 161 ; **réalisé 2010/11 16 178 921 738** ; réalisé 2009/10 (colonne comparée) **16 099 816 577** (EGP).
  Même page : 21320109 « فوائد سندات العجز الاكتواري لصندوقي التأمينات » 11 000 000 (réalisé) ; 21320111 « فوائد السندات
  المتوقع إصدارها لصالح صندوق التأمين » 0 (réalisé ; 1 085 861 839 révisé) ; total الفوائد réalisé 85 076 837 497.
- Le libellé du compte définitif n'est pas « صكوك صناديق المعاشات » : l'équivalence est DÉDUITE (même montant que la
  ligne « فوائد صكوك صناديق المعاشات » du البيان المالي, 16 179 M ; le البيان 2012/13 p. 66 dit que ces intérêts vont pour
  l'essentiel aux caisses de pension). Le « 16 179 » de 2010/11 noté plus haut comme prévision est donc le réalisé.
- **2008/09** : البيان المالي 2009/10 (capturé `mof/mof-bayan-maly-2009-10-ar.pdf`), tableau 13, p. PDF 84 : « فوائد صكوك
  التأمين والمعاشات » 15 823,9 M (متوقع), budget 2009/10 15 912,1 M — couche texte seule (polices non intégrées).
- Reste : comptes définitifs 2008/09, 2009/10 (nœuds manshurat voisins de 11055) ; texte officiel faisant l'équivalence
  21320201 = intérêts des caisses de pension.
