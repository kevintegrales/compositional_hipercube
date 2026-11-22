# Log g3_imaginacion (Fase 1 SV)

| fecha | id | consulta o fuente | resultado | util |
|---|---|---|---|---|
| 2026-11-22 | SV-1 | lectura de extraccion/*.json y corpus/corpus.csv (15 papers del corpus general candidatos a imaginacion) | sv e incluido_b decididos desde JSON y, cuando hizo falta, desde el texto bajado | sí |
| 2026-11-22 | SV-1 | sueno_vigilia/extraccion/hafner2020dreamerv1.json (ya calibrado) | filas CMO con Dreamer vs PlaNet (823.39 vs 332.97), Fig. 4 horizonte | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 1803.10122 (World Models) | Tabla 2: tau virtual/real | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 2206.14176 (DayDreamer) | sin ablacion del sueño | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 1903.00374 (SimPLe) | Tabla 1 Apendice A: N=25/50/100, modelos | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 2209.00588 (IRIS) | solo Tabla 7 de tokens (modelo) | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 1906.08253 (MBPO) | Figura 3 sin modelo / rollout length | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 2007.14535 (Dreaming, Okada 2020) | solo vigilia/sistema | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 1707.06203 (I2A) | profundidad, modelo ruidoso, copy-model | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 2011.04021 (Hamrick 2021) | Figura 3 y Tabla 11 | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 2005.05960 (Plan2Explore) | Seccion 5.4, Tablas 1-2 | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 2405.12399 (DIAMOND) | Tabla 7 y Figura 8 | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 1803.00101 / 1807.01675 / 1802.10592 (MVE, STEVE, ME-TRPO) | ablaciones de horizonte y modelo, solo figura | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 2111.00210 (EfficientZero) | Tabla 3 | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 2202.09481 (TransDreamer) | sin ablacion del sueño | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 2310.09615, 2303.07109, 2406.19320 (STORM, TWM, Delta-IRIS) | TWM Fig. 18; STORM y Delta-IRIS solo modelo | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 1911.08265 (MuZero) | Figura 3C-D | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 2310.16828, 2503.00653, 2507.13162 (TD-MPC2, DCWM, Orbis) | no entrenan con lo imaginado | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf 2410.07836, 2502.11537, 2403.09976, 2608.10386, 2603.04715, 2203.00494, 2010.02193, 2301.04104 (corpus general) | confirmacion de ablaciones de sueño: Li Fig. 4/Tabla 2, Wong Tabla 1 | sí |
| 2026-11-22 | SV-1 | incompleteideas.net/papers/sutton-90.pdf, sutton-91.pdf; dl.acm.org doi 10.1145/122344.122377 (Dyna) | sin respuesta; incluido = sin_texto | no |
