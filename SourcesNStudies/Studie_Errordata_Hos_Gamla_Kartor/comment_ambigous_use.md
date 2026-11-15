## Summering | Tolkning
## Denna artikel är viktigt när man ska jobba med refiktiering av gamla kartor

Författaren går igenom problematiken med att försöka rektifiera
gamla kartor och presentera/mappa de i GIS.
En kort historisk överblick i de olika metoder och tekniker som nyttjats för map drawing,
gängse rådande uppdragsform i hur det kan ha påverkat samt perspektivbyggandet inom kartläggningen:
T.ex. - Ofta nyttjades ett "central perspective", innan man byggde in koordinatsystem, nyttjades
valda objekt som en centrumpunkt och man då använde matematik och spatiala beräkningar av 3D värld,
och projicerade den på ett 2D plan, som åtminstone i Sverige, skulle dessutom presenteras för Kungen.
Eftersom kung är kung så kan presentationen möjligen, antaget, förskönats lite och presenterats lite bättre
än verkligt. Sedan sattes huvudfokus på att så korrekt som möjligt ange de VIKTIGA objekten utifrån
centralperspektivet - Coola byggnader, fort, centralhus and what not, medan bäckar, större bergsformationer
och dylikt lades mindre fokus på och bara rudimentärt mappades för att behålla centralperspektivet mot det viktiga.

Problematik uppkommer också att referenspunkter som ska indela kartområdet som valdes vid t.ex. slutet 1600-tal eller lite senare
i dag har flyttats helt och hållet på grund av terränguppbyggnad eller tagits bort helt p.g.a. ej möjligt återskapa referenspunkten
whatsoever == Nya kartbilder oöverensstämmer med gamla kartbilder och då blir det wtf att hitta gemensamma referenspunkter.

Finns dock fåtal ytor som hade stadiga och bevarade referenspunkter, men de är så få att de nästna är noll och varför
det är ett intressant forskningsområde bevarandet och förnyandet av äldre kartläggningar, med syftet att kunna
forska i hur bebyggelser och kolonisationer mer faktiskt hände baserat på den geodata och historiska data man kan abstrahera.

Detta gör det pretty bananas att helt blint smacka in historiska referenser i något GIS med modern presentationsform
eftersom det saknas, och möjligen är omöjligt, att ha någon error correction på bristerna i referens, och även
latent error i olika mät-/mappningstekniker mellan årtalen och då blir det i stället förstärkt error.

```
The geometric two-dimensional
cartographic representations from above, in relation to reality, are just a part of these ﬁrst maps. They often consist
of buildings that are illustrated in central perspective (Figure 1), though other objects (such as streams and hillsides)
were reproduced in a stereotyped fashion whilst other details that were considered to be of lesser importance, such
as shorelines and distant fences in the forest, were often sketched onto maps by hand (Svärdsson, 1928). This can be
seen in Figure 1. Note especially that the buildings and trees that are shown are illustrated in a central perspective.
Note also the straight lines of fences, which were not measured in detail by the surveyor. The level of detail is higher
in regard to the arable ﬁelds and their location and delineation, which were measured using the table.

An awareness of this practice is of central importance when analysing the spatiality of objects. It also raises the
question as to the level of spatial accuracy that is possible in gauging an object’s contemporary position based upon
evidence from seventeenth century maps. For the areas of a map that have been produced using the measurement
table and the following geometrical measurements, it is possible to identify divergences from the knowledge of how
the map was produced and how these divergences arose from the ﬂaws in the measurement techniques. If we
consider the historical maps over a longer time perspective, it can be said that land surveys move progressively
towards a more uniﬁed framework and praxis whereby all maps are based upon measurement alone.

Equipped with this knowledge, the earliest geometrical maps are ﬂawed and contain several kinds of geometrical
divergences that must be understood and rectiﬁed if they are to oﬀer a source material of comparable quality to
today’s landscape in a GIS.

The geometrical divergences in the earliest geometrical maps can be split into three diﬀerent groups:
. Diﬀerences in measurement techniques producing diﬀerent geometric accuracies between diﬀerent map series;
. Mixed forms of cartographic representation, measurement illustrations and stereotyped symbols; and
. Paper shrinkage variations due to paper type or quality.

Drawing styles changed over time, and in the oldest maps, lines have often been badly drawn. It was common
praxis to join the various points that had been measured with straight lines, which gave rise to a generalization of
the levels of detail.
```

![image](figure1.png)

```
Paper shrinkage is a source of geometrical
divergence that aﬀects diﬀerent generations of
maps diﬀerently, but the resulting distortions are
most often smaller than other kinds of distortions.
However, such errors tend to lie in a direction
related to how the ﬁbres of the paper lie.
```
A.k.a - Värt att ha med sig men viktigare att man i första hand behandlar och attackerar de andra större distortions som finnes.
Exempel på större distortion är skillnaderna i teknikerna för kartläggningen som skett över århundranden. PDF exemplifierar
den rimligaste gamla kartläggning som finns över Eksjö i sex olika utgåvor för att presentera distortions i förhållande till
ändring i tekniken:

```
Measurement techniques in Swedish large-
scale geometric mapping between the
seventeenth and twentieth centuries

The errors aﬀecting a map’s geometrical
component are of two kinds, systematic geometrical
divergences (e.g. paper shrinkage, scale and
orientation) and unsystematic geometrical
divergences. Unsystematic divergences occur in an
uneven fashion over a map’s surface, which means
that for some areas of the map they can be minor
in proportion, whilst in other areas they can be considerable or diﬀerent.

The cause of this problem is the two constituent elements of the measurement technique itself, both of which can
aﬀect the result:
. The measurement from the station points; and
. The construction of the connections between measurement points and/or the grid network.

The principles guiding survey procedures and the organization of station points have altered over time. This is
one of the explanations for the variations in maps from diﬀerent time periods. How, then, was measurement carried
out in the seventeenth century?

In the seventeenth century, the technique that was used was called the double intersection. By located the same
measurement points from two stations, it was possible to generate intersections that resulted in crossings marked
with new points, which were then connected in such a way that they delineated the object, such as a ﬁeld (Figure 2).
```

![image](figure2.png)

<small>Figure 2. Double intersection. The crossing or meeting point of sightlines from two diﬀerent positions of the measuring tables was the method originally
used when making large-scale maps. Looking at the map, bot straight lines and more freely drawn curves was common way to connect the measured points
(compare Figure 1).</small>

``` 
However, from the latter part of the seventeenth century and throughout the eighteenth century, another technique
was in use, namely, polar measurement. In contrast to the positioning of an object by way of intersections, this
technique entailed the measurement of the angle and distance from station points. This change in approach
probably contributed to the divergences that arose during the actual measurement procedures. The double
intersection technique was subsequently reintroduced and became the standard technique throughout the
nineteenth century (Svärdsson, 1928).

The second factor that aﬀects divergence is the organization of the station points. In ﬁrst period, when creating a
new station point, the land surveyor used the double intersection. This meant that land surveyors always checked
the new station location from at least two other positions. However, in the eighteenth century, it was standard
practise to randomly place station points using polar measurement in the landscape, which were connected by
only the length and angle measurements. This approach gave rise to an open grid net, which meant that the
errors in angle and distance measurements could be exacerbated by transposing them from one area of the map
to another. Such divergences become visible to the map reader between station points. A ﬁxed grid net was ﬁrst
introduced in conjunction with the major land partitioning that began in 1757. This system involved
positioning ﬁxed station points on a known baseline, which succeeded in reducing errors between the various
station points. This greatly assisted in improving the geometrical accuracy of the maps that were produced
from the middle of the eighteenth century onwards (Svärdsson 1928).

Today’s geodetic surveys, which use total stations, are, to a considerable extent, further developments of the
techniques that were established in the seventeenth century. During the seventeenth century, just as the case
today, mapping was done by positioning the measuring table at certain station points that were in known
relation to each other. One major diﬀerence, however, is that currently one always measures the distance from
the instrument/set-up point to the measured object itself.
``` 

Författaren drar slutsats från ovanstående att divergences (skillnader som errordata) uppstår från:
* Large-scale maps: Inakuritet vid användandet av station points, (station points transfers) i nykartläggningar över åren
* Detailed maps: På detaljerad nivå även felmätanden av objekt i deras reella/egentliga form

Slutsats att största error sker vid station points transfers, och även om ett visst område visas korrekt återgivet
inom sina station points så kan den vara felrepresenterad när man jämför mot resten av kartan:
!! Again - Central perspective result
!! Again - Potential försköning för Kungen (egen uppfattning)

```
A consequence is that whilst the
reproduction of an area surrounding one or several station points may be precise, this area in relation to the
rest of the map may not be quite as precise.

An ampliﬁcation of the angle error could also be compounded by
repeated transference in the open grid net, especially during the eighteenth century.

Consequently, the various
measurement methods that have been used mean that the geometrical digressions and errors vary not only
within a speciﬁc map but also among diﬀerent generations of maps. In seventeenth century maps, we ﬁnd a
good representation of arable land. In nineteenth century maps, the geometrical representation is accurate for
the maps in their entirety. The largest geometrical divergences are found in the maps that were produced in the
later part of the seventeenth century and during the early eighteenth century, a situation which, at least partly,
is a direct consequence of the respective techniques that were used during these periods (see Table 1 for an
summary of techniques).
```

![image](table1.png)

* En till större error gen kommer därmed från olika teknik- och metodgrunder för kartläggning,
särskilt skillnaden vid slutet av 1600-talet och över början på 1700-talet.
* Att error tracea den faktiska grunden eller anledningen till felet är sällan lika värdefullt som
att kunna uppmäta och visa felet på ett strukturerat vis och då ta med sig detta vid GIS.
(Kvantifiering och visualisering av Geographical Distortions/Divergences)

```
Visualizing and quantifying geometric distortions in historical maps

In the 1990s, Gustav Forstner developed a method for constructing what was called ‘distortion grids’, which was
followed by Jenny and Hurni’s development of MapAnalyst (2011) and Vervust’s diﬀerential distortion analysis
(2018). With the aid of a distortion grid, Jenny and Hurni (2011) show how it has become possible to visualize
the extent of the compensation of systematic geometrical errors between two-point sets. Forstner contends that
his method is, to a certain extent, subjective and dependent upon factors such as being able to identify
corresponding points in both the historic map and the modern map (Forstner, 1998).

Important for this paper is that no one has yet solved the problem how to quantify and visualize
the unsystematic distortions. To show how we can ﬁnd the extent of unsystematic distortions in historical
maps, a case with six maps for the town of Eksjö has been studied. In this unique case, it was possible to ﬁnd a
point-to-point correspondence between historical buildings and street corners in a complete series of
maps dating back to 1697. It is unusual to have a case where the points can be identiﬁed and trusted to be
exactly the same for over 300 years, which makes it possible to quantify the actual geometric distortions.
```

Basically - Man forskar fortfarande på goda och gängse metoder för att kunna finna + borträkna error data
som inte är markant urskiljbara/beräkningsbara för att ge mer korrekta rektifieringar av historiska kartor för GIS.
Och, betoning på, hur unikt det är att faktiskt finna samma referenspunkter (station points) över historik.

```
Rectiﬁcation of historical maps for subsequent analysis of geometric distortions of six maps
over the town of Eksjö

The points are numbered from north to south, where 1 is situated furthest north and 5 furthest south. The table
presents the root mean square errors (RMSEs) for each respective map and the residuals (divergences for the
individual points) for each of the respective points that are used in the transformation. A close look at the RMS
values (i.e. the average divergence for each respective map) reveals that the RMS values ﬁrst increase and then
decrease over time. This means that the geometrical divergences generally decrease the closer that one moves in
time to today. In this case, where we know the points, it also shows that the oldest maps have geometrical
divergences that are unsystematic, but as mentioned above, we do not know anything about the distortion
between the analysed points. The values also show that the largest divergences are to be found in the map from
1798, and this ﬁnding corresponds with our knowledge that is presented about the changes in measurement
techniques.

In summary, it can be stated that there are local geometric unsystematic distortions in the old large-scale maps
and that these problems arise partly from the fact that the maps contain geometrical divergences that cannot be
identiﬁed in advance. What cannot be seen from Table 2, however, is the degree to which the areas lying
between and surrounding the ﬁve points have been aﬀected by the transformation. To show this in principle, a
hypothetical example has been constructed.
```

![image](table2.png)

```
Summary of why divergences and how to address

The problem of information transference from historical maps into a GIS stems largely from the actual meeting of
old source material and modern technology. The internal logic of the modern measurement technique and the
geographical information technique both presume that errors that are detected in the map material are, as a
rule, systematic in character and evenly distributed and that points that are stable over time in the diﬀerent
maps can be unproblematically located. The oldest geometrical maps are characterized, however, by geometrical
variations that occur within each map generation and each individual map.

The vital question is about how one should go about identifying and isolating the geometrical divergences from
actual spatial changes. The ideal solution would be to successfully compensate for the geometrical divergences
whilst at the same time retaining the ‘real’ spatial changes between the points in time. These two aims,
therefore, stand in opposition to each other.

It can thus be said that the objects have both ‘position errors’ and
angle errors, or an unsystematic geometric distortion is distributed in between them, while still holding the correct
internal geometry within each object. This is a typical error for the oldest historical maps and can suggest that
although certain areal divisions exhibit a high degree of geometric correlation, they do not necessarily correlate with
other areal divisions.

The advantages of the described GIS methodology are that it is a quick and reliable approach for transforming
maps that contain systematic geometrical divergences. There are, however, a number of disadvantages. First, one
must reduce the objects or areal divisions into points. Second, it cannot compensate for unsystematic divergences.
Third, because one is unaware of any eventual unsystematic divergences that the original map may contain, it is
possible to implant erroneous spatial variations between the respective maps.
```

```
CONCLUSION

The main conclusion of this paper is that geometrical errors can be distributed both systematically and
unsystematically in geometric maps. The most commonly used method employed by today’s geographical
information technology for correcting geometrical errors is founded upon the premise that corresponding
points can be identiﬁed and that the distortion can be either systematically redistributed, in between points, or
become interpolated (Vervust et al., 2018). A consequence of this is that an existing unsystematic geometric
distortion can be extrapolated in the rectiﬁed maps. A discord exists then between the characteristics of the
source materials (geometrical properties) on the one hand and the premises and methods that are used in
modern geographical information technology on the other.

The identiﬁed unsystematic errors in the oldest Swedish geometric maps correspond to the errors coming with
the diﬀerent measurement techniques that are used. The measurement techniques changed over time and maps
become more spatially accurate over time. The oldest geometric maps are combinations of diﬀerent
representation forms. The parts that are drawn based on measurement have relatively high geometrical
precision due to the practice of double intersection by the land surveyors. However, eighteenth-century maps
have lower accuracy, which corresponds to the introduction of the polar measurement methods instead of the
double intersection method. This was shown to be correlated with the empirical ﬁndings in the rectiﬁcation of
the maps from the town of Eksjö.

The systematic and unsystematic geometric distortions in the oldest maps can be characterized as appearing in
between islands of areas of relatively correct geometry. This phenomenon comes from the fact that distortions often
appeared in between diﬀerent station points in the mapping process.

The discord between GIS and geometrical maps from the seventeenth to nineteenth centuries is particularly
problematic in the analysis of spatial change, which requires precise geometric accuracy. This paper ﬁnally
argues that it is necessary to strive towards utilizing our capacity to use former knowledge and analysis of the
unsystematic divergences in the oldest maps. Rectiﬁcation needs to be achieved in a way in which systematic
and unsystematic geometric distortions are identiﬁed and treated in the rectiﬁcation process.

The ﬁnal conclusion is that currently available GIS software does not allow for map transformations at
the global (whole-map) level if one also wishes to retain the inner geometry of any local areas or objects
that have geometries that diﬀer from the map as a whole (cf Jongepier et al. 2016). A consequence of
using contemporary GIS software in cases where maps contain unsystematic geometrical divergences is
that the rectiﬁcation will be ambiguous. Whilst the results may give the impression of a close correlation,
the corrections that are made may also give rise to new and extended extrapolated spatial divergences in
the rectiﬁed map.
```
