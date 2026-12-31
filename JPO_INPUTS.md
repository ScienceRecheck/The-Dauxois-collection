# JPO-01 · From each printed rate to its input file

[Source guide](SOURCES.md) · [Finding](FINDINGS.md#jpo-01) · [Published table, PDF p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2023_JPO_OnukiJoubaudDauxois.pdf#page=10) · [Data statement, p. 20](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2023_JPO_OnukiJoubaudDauxois.pdf#page=20)

Each link points to the specific file at [revision `7167b6917c`](https://github.com/yonuki-models/numerical-simulation-aai/tree/7167b6917ce05b9c34a521f7115456ffc3c81220). We inspected the original input files without running third-party code. The table gives the published normalized growth rate and the two angle inputs. Use the [transcription](audit/results/onuki.tsv), [full-period results](audit/results/floquet.tsv) and [second implementation](audit/recheck.py) to compare the outputs.

The 58 rows contain 57 distinct linear parameter sets. Runs 1 and 2 have different grids. Runs 44, 48, 51, 52 and 54 require five decimal places. The scope excludes nonlinear simulations and the optimization of the initial angle.

| Run | Input at reviewed commit | Printed tan θ | Input tan θ | Printed rate |
|---:|---|---:|---:|---:|
| 1 | [`control/exRo10N3e06.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N3e06.in) | 15.8 | 15.799292588791753 | 0.0613 |
| 2 | [`control/exRo10N3e06_LES.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N3e06_LES.in) | 15.8 | 15.799292588791753 | 0.0613 |
| 3 | [`control/exRo10N3e06nu6_LES.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N3e06nu6_LES.in) | 15.8 | 15.799292588791753 | 0.0623 |
| 4 | [`control/exRo10N6e06.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N6e06.in) | 31.78 | 31.780890484692215 | 0.0628 |
| 5 | [`control/exRo10N8e06.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N8e06.in) | 42.42 | 42.41404911700839 | 0.0629 |
| 6 | [`control/exRo10N10e06.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N10e06.in) | 53.04 | 53.03930205517414 | 0.0629 |
| 7 | [`control/exRo10N6e08.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N6e08.in) | 105.6 | 105.63185125709008 | 0.0449 |
| 8 | [`control/exRo10N8e07.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N8e07.in) | 67.87 | 67.87195358418182 | 0.0580 |
| 9 | [`control/exRo10N10e05.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N10e05.in) | 38.43 | 38.424182489676994 | 0.0603 |
| 10 | [`control/exRo10N5e04.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N5e04.in) | 15.25 | 15.253099411813544 | 0.0517 |
| 11 | [`control/exRo10N7e03.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N7e03.in) | 18.16 | 18.16149871883611 | 0.0401 |
| 12 | [`control/exRo10N4e02.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N4e02.in) | 9.178 | 9.179059047636636 | 0.0264 |
| 13 | [`control/exRo10N2e05.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N2e05.in) | 7.526 | 7.523616151824865 | 0.0582 |
| 14 | [`control/exRo10N4e07.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N4e07.in) | 33.86 | 33.86751147240277 | 0.0579 |
| 15 | [`control/exRo10N3e04.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N3e04.in) | 9.084 | 9.082145946856393 | 0.0510 |
| 16 | [`control/exRo10N3e055.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N3e055.in) | 13.25 | 13.244975986723755 | 0.0617 |
| 17 | [`control/exRo10N2e025.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N2e025.in) | 4.737 | 4.73658160843169 | 0.0317 |
| 18 | [`control/exRo10N2e03.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N2e03.in) | 5.054 | 5.0540241745704835 | 0.0381 |
| 19 | [`control/exRo10N4e05.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N4e05.in) | 15.3 | 15.301790744876888 | 0.0598 |
| 20 | [`control/exRo10N3e07.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N3e07.in) | 25.34 | 25.34129699390568 | 0.0577 |
| 21 | [`control/exRo10N2e075.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N2e075.in) | 23.2 | 23.2 | 0.0520 |
| 22 | [`control/exRo10N3e05.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo10N3e05.in) | 11.43 | 11.426845583974607 | 0.0594 |
| 23 | [`control/exRo99N2e06.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo99N2e06.in) | 10.56 | 10.562007384962387 | 0.0561 |
| 24 | [`control/exRo99N4e06.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo99N4e06.in) | 21.39 | 21.384902676888665 | 0.0571 |
| 25 | [`control/exRo99N3e07.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo99N3e07.in) | 25.67 | 25.66993052840878 | 0.0504 |
| 26 | [`control/exRo99N3e05.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo99N3e05.in) | 11.56 | 11.554124804588186 | 0.0553 |
| 27 | [`control/exRo99N2e05.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo99N2e05.in) | 7.61 | 7.60846896556725 | 0.0542 |
| 28 | [`control/exRo98N3e04.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo98N3e04.in) | 9.29 | 9.288705058654122 | 0.0451 |
| 29 | [`control/exRo98N2e035.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo98N2e035.in) | 5.581 | 5.580942882841434 | 0.0394 |
| 30 | [`control/exRo98N4e07.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo98N4e07.in) | 34.89 | 34.88992691307907 | 0.0438 |
| 31 | [`control/exRo98N2e08.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo98N2e08.in) | 11.15 | 11.153507071768951 | 0.0329 |
| 32 | [`control/exRo98N3e065.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo98N3e065.in) | 20.08 | 20.080865092349555 | 0.0489 |
| 33 | [`control/exRo97N5e04.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo97N5e04.in) | 15.79 | 15.782407135795225 | 0.0428 |
| 34 | [`control/exRo97N3e06.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo97N3e06.in) | 16.45 | 16.451749527025992 | 0.0468 |
| 35 | [`control/exRo97N3e055.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo97N3e055.in) | 13.76 | 13.759271621548706 | 0.0481 |
| 36 | [`control/exRo97N4e05.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo97N4e05.in) | 15.87 | 15.867476169826125 | 0.0479 |
| 37 | [`control/exRo97N3e07.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo97N3e07.in) | 12.82 | 12.816707845620886 | 0.0399 |
| 38 | [`control/exRo97N2e055.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo97N2e055.in) | 9.075 | 9.078435988649145 | 0.0474 |
| 39 | [`control/exRo96N2e05.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo96N2e05.in) | 7.922 | 7.919595949289332 | 0.0431 |
| 40 | [`control/exRo96N3e06.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo96N3e06.in) | 16.73 | 16.728448822290726 | 0.0421 |
| 41 | [`control/exRo96N2e07.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo96N2e07.in) | 8.448 | 8.448620449517186 | 0.0360 |
| 42 | [`control/exRo96N2e065.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo96N2e065.in) | 13.78 | 13.77601435207482 | 0.0378 |
| 43 | [`control/exRo95N6e06.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo95N6e06.in) | 34.29 | 34.286995530375656 | 0.0379 |
| 44 | [`control/exRo95N6e01.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo95N6e01.in) | 13.45 | 13.450220981249506 | 0.00983 |
| 45 | [`control/exRo95N2e04.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo95N2e04.in) | 6.359 | 6.359438654472578 | 0.0359 |
| 46 | [`control/exRo94N5e02.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo94N5e02.in) | 12.36 | 12.359865745630088 | 0.0188 |
| 47 | [`control/exRo93N8e03.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo93N8e03.in) | 22.68 | 22.67946286212012 | 0.0259 |
| 48 | [`control/exRo92N6e01.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo92N6e01.in) | 14.03 | 14.029971885613712 | 0.00811 |
| 49 | [`control/exRo91N3e02.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo91N3e02.in) | 7.71 | 7.703254182486776 | 0.0150 |
| 50 | [`control/exRo9N6e06.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo9N6e06.in) | 17.99 | 17.98545419220766 | 0.0255 |
| 51 | [`control/exRo9N3e01.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo9N3e01.in) | 7.184 | 7.183640751349169 | 0.00691 |
| 52 | [`control/exRo9N10e01_LES.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo9N10e01_LES.in) | 24.2 | 24.196694563055047 | 0.00704 |
| 53 | [`control/exRo9N5e02.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo9N5e02.in) | 13.16 | 13.159260047586264 | 0.0141 |
| 54 | [`control/exRo89N6e01.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo89N6e01.in) | 14.75 | 14.746754821918543 | 0.00650 |
| 55 | [`control/exRo88N8e03.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo88N8e03.in) | 24.81 | 24.812945929782014 | 0.0172 |
| 56 | [`control/exRo87N4e02.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo87N4e02.in) | 11.13 | 11.130028358005204 | 0.0109 |
| 57 | [`control/exRo85N6e06.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo85N6e06.in) | 19.73 | 19.732612599450686 | 0.0165 |
| 58 | [`control/exRo8N6e06.in`](https://github.com/yonuki-models/numerical-simulation-aai/blob/7167b6917ce05b9c34a521f7115456ffc3c81220/control/exRo8N6e06.in) | 13.76 | 13.755907821732448 | 0.0111 |
