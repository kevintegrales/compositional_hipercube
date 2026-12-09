# Registro de búsquedas

Cada fila es una búsqueda (web, arXiv, Semantic Scholar, lista de citas, etc.).
«Útil» = aportó al menos un paper candidato al corpus.

### Ampliación del 22 de noviembre de 2026

| Línea de búsqueda | Artículos añadidos | Registro de fuentes y comparaciones |
|---|---:|---|
| Capacidad, cuantización e identidad exacta | 6 | [Detalle por artículo](parcial/ampliacion20_cuant.md) |
| Clasificación frente a regresión | 7 | [Detalle por artículo](parcial/ampliacion20_perdida.md) |
| Predicción de trayectorias y evaluación con varias hipótesis | 7 | [Detalle por artículo](parcial/ampliacion20_modos.md) |

### Búsquedas previas

| Fecha | Fase | Consulta / fuente | Resultado | ¿Útil? |
|---|---|---|---|---|
| 2026-11-08 | 0 | Lectura de `docs/main.pdf` (caps. I.2, III, IV, V, VI) para la rúbrica | Definiciones y ejemplos de la rúbrica; sin búsquedas externas | sí |
| 2026-11-08 | 1 | Lista de Referencias de `docs/main.pdf` (pp. 65–68) → `corpus/semilla.csv` | 51 referencias: 33 candidatas, 18 de exclusión probable | sí |
| 2026-11-08 | 1 | Acceso a texto completo: arxiv.org, export.arxiv.org, ar5iv, openreview.net, rlj.cs.umass.edu, huggingface.co, api.semanticscholar.org | **Bloqueados** por la política de red de la sesión | no |
| 2026-11-08 | 1 | WebSearch: «Harnessing Discrete Representations for Continual Reinforcement Learning Meyer White Machado» | Confirma arXiv:2312.01203, RLJ vol. 2 (2024) pp. 606–628 | sí |

<!-- exp_modelos_mundo -->
| 2026-11-08 | 1 | Semantic Scholar /citations de arXiv:2010.02193, 2312.01203, 2503.00653 | 429 Too Many Requests en las tres; se pasó a WebSearch | no |
| 2026-11-08 | 1 | WebSearch: discrete vs continuous latent ablation world model categorical Gaussian Atari DreamerV3 | Dreamer-SAC (2608.10386), tesis TU Delft MinAtar | sí |
| 2026-11-08 | 1 | WebSearch: IRIS STORM transformer world model discrete tokens vs continuous latent ablation | Delta-IRIS 2406.19320, Orbis 2507.13162 | sí |
| 2026-11-08 | 1 | WebSearch: Delta-IRIS continuous vs discrete tokens; quantization rollout error compounding | Delta-IRIS, Orbis; nada específico de error de cuantización | sí |
| 2026-11-08 | 1 | WebSearch: categorical latent stochastic environment world model ablation Gaussian vs categorical | GIT-STORM 2410.07836, DreamingV2 2203.00494, Probabilistic Dreaming 2603.04715 | sí |
| 2026-11-08 | 1 | WebSearch: STORM categorical latent ablation continuous latent | STORM 2310.09615 (sin ablación de latente); GIT-STORM Tabla 7 | sí |
| 2026-11-08 | 1 | WebSearch: world model FSQ VQ Minigrid DMControl ablation one-hot vs continuous | Solo DCWM y Meyer (ya en semilla); Surprising Effectiveness 2211.15944 (línea base continua, no revisado) | no |
| 2026-11-08 | 1 | WebSearch: TWM discrete vs Gaussian latent Atari 100k | TWM 2303.07109, Smaller World Models 2010.05767 | sí |
| 2026-11-08 | 1 | WebSearch: one-hot vs binary vs continuous plasticity RL 2025 | Temporal Consistency meta-RL 2603.02935 (Tabla 13) | sí |
| 2026-11-08 | 1 | WebSearch: discrete vs continuous latent robotics manipulation FSQ Dreamer | PhysGen 2603.00110 y Dual-Process Skill 2607.10625 (no son modelos del mundo con latente discreto; no revisados) | no |
| 2026-11-08 | 1 | WebSearch: cites DreamerV2 discrete latents ... DreamerV3 variant 2025 | Repite Dreamer-SAC y tesis; aparece paper NeurIPS 2026 con Dreamer continuo (neurips.cc no accesible, no revisado) | no |
| 2026-11-08 | 1 | WebSearch: Mitrea TU Delft thesis arXiv | Sin versión arXiv; PDF del repositorio da 403 desde el proxy (no eludido) | no |
| 2026-11-08 | 1 | WebSearch: hybrid discrete continuous latent world model Atari categorical vs Gaussian | Simulus 2502.11537 | sí |
| 2026-11-08 | 1 | WebSearch: DreamerV3 ablation continuous latent sim-to-real | Sin nuevos candidatos con texto accesible | no |
| 2026-11-08 | 1 | WebSearch: discrete latent stochastic multimodal Minigrid MiniHack ablation | Tesis UAlberta Minigrid (no arXiv, no revisada) | no |
| 2026-11-08 | 1 | WebFetch neurips.cc/virtual/2026/159492 | Host no permitido en la red de la sesión | no |
| 2026-11-08 | 1 | PDF+grep: 2608.10386, 2410.07836, 2507.13162, 2603.02935, 2203.00494, 2603.04715, 2406.19320, 2502.11537, 2310.09615, 2303.07109, 2010.05767 | Ver corpus/parcial/exp_modelos_mundo.csv | sí |

<!-- exp_modos -->
| 2026-11-08 | 1 | Semantic Scholar search «Planning in Stochastic Environments with a Learned Model» | Encontrado (paperId 899b2255...); sin arXiv | sí |
| 2026-11-08 | 1 | Semantic Scholar /citations de Stochastic MuZero | 429 Too Many Requests (1 intento); se sustituye por WebSearch | no |
| 2026-11-08 | 1 | WebSearch «latent action model VQ vs continuous latent action ablation LAPO Genie» | LAPO, Nikulin 2502.00379, LAOF, villa-X, 2506.15691, 2605.24931, 2605.04678 | sí |
| 2026-11-08 | 1 | WebSearch «mixture density vs deterministic predictor ablation JEPA world model stochastic latent» | MoP-JEPA (semilla), GMJE 2603.26799 | sí |
| 2026-11-08 | 1 | WebSearch «categorical latent vs Gaussian latent stochastic environment world model ablation» | Dreamer-SAC 2608.10386, GIT-STORM 2410.07836, AD3 2403.09976, DCWM (semilla) | sí |
| 2026-11-08 | 1 | WebSearch «stochastic world model latent diffusion predictor vs deterministic predictor JEPA ablation multimodal futures» | FlowWM 2606.29059, VFMF 2512.11225, Flow-JEPA 2608.29029 | sí |
| 2026-11-08 | 1 | WebSearch «continuous latent action model vs VQ latent actions comparison CLAM» | CLAM 2505.04999 (Garrido ya en semilla) | sí |
| 2026-11-08 | 1 | WebSearch «papers citing Planning in Stochastic Environments ... chance codes ablation» | Solo el paper original y reseñas; ningún citante útil | no |
| 2026-11-08 | 1 | WebSearch «JEPA discrete tokens stochastic predictor latent variable ablation categorical vs Gaussian» | Discrete JEPA (semilla), Var-JEPA 2603.20111 (no revisado: sin ablación categórico vs gaussiano según el resumen) | no |
| 2026-11-08 | 1 | PDF + pdftotext de 2312.10812, 2506.15691, 2511.16407, 2507.23682, 2608.10386, 2410.07836, 2403.09976, 2603.26799, 2605.04678, 2502.00379, 2605.24931, 2505.04999, 2606.29059, 2608.29029, 2512.11225 (papers/x<arxiv>.pdf/.txt) | Todos descargados y revisados con grep | sí |

<!-- exp_perdida -->
| 2026-11-08 | 1 | Semantic Scholar /citations arXiv:2403.03950 (Farebrother), limit 100 | 429 al primer intento; OK tras reintento; ~40 títulos relevantes filtrados por palabra clave | sí |
| 2026-11-08 | 1 | Semantic Scholar /citations arXiv:1806.04613 (Imani & White), limit 100 | ídem; aportó 2402.13425, 2406.06309, 2501.19383, 2209.14513, 2409.12799, 2510.00885, 2512.01160 | sí |
| 2026-11-08 | 1 | arXiv PDF + pdftotext de 10 candidatos (grep ablation/MSE/HL-Gauss/Table) | 4 sí, 3 dudoso, 3 no | sí |
| 2026-11-08 | 1 | WebSearch (no ejecutada: las citas de S2 dieron suficientes candidatos) | n/a | no |

<!-- exp_redondeo_identidad -->
| 2026-11-08 | 1 | S2 /citations arXiv:2312.01203 (Meyer) | 14 citantes; candidato DWMR (2603.01748), Selftok; revisados, ninguno entra | no |
| 2026-11-08 | 1 | S2 /citations arXiv:2411.08706 (LPN) | 429 en 1er intento, ok al reintentar; candidato Latent Heuristic Search (2605.17137): no entra; NLI ya en semilla | no |
| 2026-11-08 | 1 | S2 /citations arXiv:2506.14373 (Discrete JEPA) | 4 citantes, ninguno de redondeo/identidad con comparación accesible | no |
| 2026-11-08 | 1 | WebSearch: #Exploration SimHash vs pseudo-count | Tang 2017 (1611.04717): TRPO vs TRPO-SimHash, Tabla 1 | sí |
| 2026-11-08 | 1 | WebSearch: quantization rollout error compounding discrete latent long-horizon | Fu 2026 (cuantiza pesos, no entra); LpWM 2608.22764 entra (dispersión, bit 1); no se halló paper de error de rollout discreto vs continuo con/sin cuantización | sí |
| 2026-11-08 | 1 | Revisión directa: Go-Explore 1901.10995 y 2004.12919 (celdas) | solo celdas discretas, sin contraste continuo | no |
| 2026-11-08 | 1 | Pendiente no cubierto: caché/transposición, síntesis de programas con tokens vs latentes (solo vía LHS/LPN citantes) | sin hallazgos adicionales | no |

<!-- exp_tokenizadores -->
| 2026-11-08 | 1 | Semantic Scholar /citations arXiv:2309.15505 (FSQ), limit 100 | 100 citas; candidatos iFSQ, Zou2026, SMAP, ContRec, ViQ | sí |
| 2026-11-08 | 1 | Semantic Scholar /citations arXiv:2406.11838 (MAR) | 429 y respuesta vacía tras reintento | no |
| 2026-11-08 | 1 | Semantic Scholar /citations arXiv:2410.06424 (rotation trick), limit 100 | 100 citas; candidatos Gaussian VQ, SoftVQ-VAE, CODA, SMAP | sí |
| 2026-11-08 | 1 | WebSearch continuous vs discrete tokens same AR model (Fluid) | Fluid 2410.13863 | sí |
| 2026-11-08 | 1 | WebSearch one-hot vs embedding codebook ablation VQ world model | solo DCWM y Meyer (ya en semilla) y preprint Tariolle sin verificar | no |
| 2026-11-08 | 1 | WebSearch finite scalar quantization ablation vs VQ LFQ same architecture | 2405.16728, ViQ, iFSQ | sí |
| 2026-11-08 | 1 | WebSearch continuous latent noise bottleneck vs VQ controlled | l-DeTok 2507.15856, SMAP, iFSQ | sí |
| 2026-11-08 | 1 | WebSearch discrete vs continuous audio tokens LM same architecture | Wang 2025 (2508.17863); sin comparación de códec en generación de audio | sí |
| 2026-11-08 | 1 | Descarga y grep de 12 PDFs (arXiv) en papers/ | 7 sí, 4 dudoso, 1 no | sí |

<!-- semillas_a -->
| 2026-11-08 | 1 | hafner2021dreamerv2 .. macfarlane2025lpn (grep sobre .txt locales) | 15 textos revisados con grep de ablación/tablas | sí |
| 2026-11-08 | 1 | openreview.net/pdf?id=X6D9bAHhBQ1 (WebFetch) | ENOTFOUND: dominio no permitido en la sesión | no |
| 2026-11-08 | 1 | WebSearch: Planning in Stochastic Environments with a Learned Model pdf | solo fichas y enlaces a OpenReview, sin texto | no |

<!-- semillas_b -->
| 2026-11-08 | 1 | WebSearch: título de macfarlane2026nli | arXiv 2604.18907 (ICLR 2026), descargado | sí |
| 2026-11-08 | 1 | papers/macfarlane2026nli.txt (grep ablation/discrete/continuous/CE/MSE) | sí | sí |
| 2026-11-08 | 1 | papers/cui2026jepaanything.txt (grep ablation/discrete/continuous/CE/MSE) | no | no |
| 2026-11-08 | 1 | papers/hafner2019planet.txt (grep ablation/discrete/continuous/CE/MSE) | no | no |
| 2026-11-08 | 1 | papers/hansen2024tdmpc2.txt (grep ablation/discrete/continuous/CE/MSE) | sí | sí |
| 2026-11-08 | 1 | papers/bruce2024genie.txt (grep ablation/discrete/continuous/CE/MSE) | sí | sí |
| 2026-11-08 | 1 | papers/oord2017vqvae.txt (grep ablation/discrete/continuous/CE/MSE) | sí | sí |
| 2026-11-08 | 1 | papers/esser2021vqgan.txt (grep ablation/discrete/continuous/CE/MSE) | no | no |
| 2026-11-08 | 1 | papers/yu2022vitvqgan.txt (grep ablation/discrete/continuous/CE/MSE) | eje | no |
| 2026-11-08 | 1 | papers/yu2024magvit2.txt (grep ablation/discrete/continuous/CE/MSE) | sí | sí |
| 2026-11-08 | 1 | papers/pan2021fta.txt (grep ablation/discrete/continuous/CE/MSE) | sí | sí |
| 2026-11-08 | 1 | papers/baevski2020wav2vec2.txt (grep ablation/discrete/continuous/CE/MSE) | sí | sí |
| 2026-11-08 | 1 | papers/zeghidour2021soundstream.txt (grep ablation/discrete/continuous/CE/MSE) | eje | no |
| 2026-11-08 | 1 | papers/dhariwal2020jukebox.txt (grep ablation/discrete/continuous/CE/MSE) | sí | sí |
| 2026-11-08 | 1 | papers/caron2020swav.txt (grep ablation/discrete/continuous/CE/MSE) | sí | sí |
| 2026-11-08 | 1 | papers/caron2021dino.txt (grep ablation/discrete/continuous/CE/MSE) | sí | sí |
| 2026-11-08 | 1 | papers/ellis2021dreamcoder.txt (grep ablation/discrete/continuous/CE/MSE) | no | no |

<!-- orquestador -->
| 2026-11-08 | 1 | Descarga directa de PDFs de arXiv para las 51 semillas y los incluidos de la expansión | todos los títulos coinciden con el PDF | sí |
| 2026-11-08 | 1 | openreview.net/pdf?id=X6D9bAHhBQ1 (Stochastic MuZero) | devuelve una página HTML, no el PDF; no se intentó eludir | no |
| 2026-11-08 | 2 | Extracción: 59 subagentes leyeron `papers/<id>.txt` (sin búsquedas web) | 59 JSON válidos, 305 condiciones, 484 comparaciones | sí |

<!-- sueno_vigilia · fase 0 -->
| 2026-11-22 | SV-0 | WebSearch: RAMESES publication standards realist syntheses (Wong et al. 2013) | Confirmado: BMC Medicine 11:21, doi:10.1186/1741-7015-11-21; base CMO de la Tarea B | sí |
| 2026-11-22 | SV-0 | WebSearch: evidence gap maps Snilstveit 2016 | Confirmado: J Clin Epidemiol 79:120–129 (PMID 27387966); base del mapa de brechas | sí |
| 2026-11-22 | SV-0 | WebSearch: Moerland et al. Model-based RL: A Survey | Confirmado: arXiv:2006.16712; FnTML 16(1):1–118, doi:10.1561/2200000086 | sí |
| 2026-11-22 | SV-0 | WebSearch: Hamrick et al. On the role of planning in model-based deep RL | Confirmado: arXiv:2011.04021, ICLR 2021; ablaciones de MuZero (candidato frontera para el corpus) | sí |
| 2026-11-22 | SV-0 | Prueba de red: arxiv.org (200), export.arxiv.org y api.semanticscholar.org (429) | arXiv accesible para PDFs; APIs con límite de tasa | no |
| 2026-11-22 | SV-0 | PDF entregado por el usuario: Bazhenov et al., arXiv:2606.08447 | Sleep-inspired replay (SRC) tras varias tareas; entra a calibración y corpus (grupo 4) | sí |
| 2026-11-22 | SV-0 | PDF entregado por el usuario: Behrouz et al., arXiv:2606.03979 | «Language Models Need Sleep»: consolidación + dreaming en LLMs; entra a calibración y corpus | sí |
| 2026-11-22 | SV-0 | papers/bazhenov2026src.txt (ya existía, sin descarga) | lectura completa del paper, 4 páginas | sí |
| 2026-11-22 | SV-0 | grep de ablat/replay/Figure/ratio sobre el texto | no hay ablaciones distintas de SRC sí/no ni de N tareas | sí |
| 2026-11-22 | SV-0 | papers/behrouz2026llmsleep.pdf y .txt (ya existían, no se bajó) | leído con grep (ablat, without, dream, Table, Figure) y secciones 3.2-3.4, 4.1-4.2, App. B | sí |
| 2026-11-22 | SV-0 | sueno_vigilia/rubrica_sv.md y rubrica/rubrica.md | leídos completos | sí |
| 2026-11-22 | SV-0 | https://arxiv.org/pdf/1406.2751 (curl a papers/bornschein2015rws.pdf) | PDF v4 descargado | sí |
| 2026-11-22 | SV-0 | pdftotext -layout papers/bornschein2015rws.pdf | texto extraído, 783 líneas; grep de ablat/sleep/Table/Figure | sí |
| 2026-11-22 | SV-0 | https://arxiv.org/pdf/2006.08381 (curl a papers/ellis2021dreamcoder.pdf) | PDF v1 descargado, 4.8 MB; título difiere del del encargo | sí |
| 2026-11-22 | SV-0 | pdftotext -layout papers/ellis2021dreamcoder.pdf | 999 líneas; solo texto principal, sin suplemento S1-S13 | sí |
| 2026-11-22 | SV-0 | grep local (ablat, without, dream, sleep, fantas, replay, Table, Figure, horizon, ratio, mix) | ubicadas Fig. 6A-B, p. 7-8 (dreaming, 50/50), p. 9 (3.7% a 79.6%), p. 13 | sí |
| 2026-11-22 | SV-0 | https://arxiv.org/pdf/1912.01603 | descargado a papers/hafner2020dreamerv1.pdf (v3), convertido con pdftotext | sí |
| 2026-11-22 | SV-0 | grep local del texto (ablat, horizon, PlaNet, Table, Figure, Appendix) | ubicados Fig. 4, 7, 8, 10, 11, Sec. 6, Apéndices A, D, G | sí |
| 2026-11-22 | SV-0 | arxiv.org/pdf/1705.08690 (curl a papers/shin2017dgr.pdf) | PDF descargado (v3); sin suplemento | sí |
| 2026-11-22 | SV-0 | papers/shin2017dgr.txt (pdftotext -layout) | texto completo extraído; Sec. 3-5, Fig. 1-7, Tabla 1 | sí |
| 2026-11-22 | SV-0 | grep ablat/ratio/iteration/supplement en el texto | sin apéndice; r sin valor; hiperparámetros remitidos al suplemento | no |
| 2026-11-22 | SV-0 | Prueba de red (35 hosts académicos) | Accesibles: arxiv.org, proceedings.neurips.cc, proceedings.mlr.press, openreview.net (redirige), github; api.semanticscholar.org con 429. Bloqueados: export.arxiv.org, api.openreview.net, api.openalex.org, api.crossref.org, papers.nips.cc, jmlr, aaai, ijcai, aclanthology, nature, elifesciences, biorxiv, pmc, europepmc, dblp, cs editoriales con muro de pago, entre otros | no |
| 2026-11-22 | SV-1 | Re-prueba de red tras ampliar dominios | Nuevos accesibles: api.crossref.org, papers.nips.cc, jmlr, aaai, ijcai, aclanthology, elifesciences, pmc. OpenAlex con cuota diaria compartida agotada; export.arxiv, api.openreview (403), PDFs de openreview (403), nature (PDF), dblp (anti-bot) siguen sin servir | no |
| 2026-11-22 | SV-2 | arxiv.org/abs/2006.08381 y /pdf/2006.08381v2, v3 (curl) | Solo existe v1 (v2 y v3 devuelven 404); sin suplemento; ablaciones quedan «solo figura» | no |
| 2026-11-22 | SV-2 | proceedings.neurips.cc / papers.nips.cc 2017 hash 0efbe98067c6c73dba1250d2beaa81f9 (Paper.pdf y Supplemental.zip/.pdf) | Paper.pdf descargado a papers/shin2017dgr_nips.pdf (10 págs, sin suplemento); Supplemental 404 en ambos hosts; r sigue sin valor | no (para r) |

<!-- sueno_vigilia · fase 1 · g1_wakesleep_log -->
| 2026-11-22 | SV-1 | arXiv PDFs directos: 1805.10469, 2007.03132, 2107.06393, 1312.6114, 1506.03877, 1610.09900, 2008.03519, 2212.13345, 1610.05735, 2401.08623, 2102.02409 | descargados y verificados con pdftotext | sí |
| 2026-11-22 | SV-1 | arXiv PDFs directos: 2002.09737, 2205.11640, 1907.00031, 1401.4082, 2403.10610, 1402.0030, 1602.06725, 2103.00668, 1509.00519, 2306.07856 | descargados; Hewitt 2020 (Tablas 4-5) y Le 2019 son las comparaciones sleep vs wake | sí |
| 2026-11-22 | SV-1 | arXiv PDFs directos: 1805.11051, 1703.06290, 1509.06812, 2109.04261 | Deperrois 2022 (Tabla 1 suplementos) y Thiele 2017 aportan ablaciones de sueño | sí |
| 2026-11-22 | SV-1 | arXiv 1602.06701, 1704.02916, 1605.06376, 1705.10306, 1705.11140, 1707.09627, 2002.11776 | sin menciones de wake/sleep, o id equivocado (2002.11776 no era el paper buscado); borrados | no |
| 2026-11-22 | SV-1 | WebSearch: wake-sleep algorithm ablation sleep phase amortized inference | halló 2002.09737, 2205.11640, 2007.03132 | sí |
| 2026-11-22 | SV-1 | WebSearch: reweighted wake-sleep discrete latent hierarchical VAE | sin comparación nueva; confirma 1805.10469 | no |
| 2026-11-22 | SV-1 | WebSearch: wake-sleep amortized inference probabilistic programs prior samples ablation | halló 2306.07856, 2403.10610, 2103.00668 | sí |
| 2026-11-22 | SV-1 | WebSearch: wake-sleep VAE sleep update vs wake update 2019-2021 | halló 1402.0030, 1602.06725; sin papers nuevos con ablación | no |
| 2026-11-22 | SV-1 | WebSearch: Helmholtz machine wake-sleep revisited fantasies vs real data | halló 1805.11051, 1509.06812 | sí |
| 2026-11-22 | SV-1 | WebSearch: wake-sleep dreams fantasies ablation without sleep program induction | halló 1703.06290, 2109.04261 | sí |
| 2026-11-22 | SV-1 | Hinton et al. 1995 (Science) y Dayan et al. 1995 (Neural Computation) | sin texto en fuentes permitidas; marcados sin_texto | no |

<!-- sueno_vigilia · fase 1 · g2_programas_log -->
| 2026-11-22 | SV-1 | WebSearch: DreamCoder wake-sleep supplement ablation no dreaming | Ubica PDF arXiv 2006.08381 y versiones PLDI; sin cifras de ablacion | sí |
| 2026-11-22 | SV-1 | web.mit.edu/ellisk/www/dreamcodersupplement.pdf; par.nsf.gov/servlets/purl/10320121 | 403 del proxy; suplemento no accesible | no |
| 2026-11-22 | SV-1 | arxiv.org/pdf: 2006.08381, 2106.11053, 2211.16605, 2310.19791, 1902.06349, 1906.04604 | PDFs descargados y revisados con grep | sí |
| 2026-11-22 | SV-1 | WebSearch: DreamDecompiler | arXiv 2306.07856 (ICML 2024) | sí |
| 2026-11-22 | SV-1 | WebSearch: wake-sleep library learning ARC fantasies ablation | Sin papers ARC con wake-sleep propios; apunta a 2205.11558 | no |
| 2026-11-22 | SV-1 | WebSearch: ShapeCoder / program synthesis dreaming fantasies | ShapeCoder 2305.05661, AbstractBeam 2405.17514, PLAD 2011.13045 | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf: 2306.07856, 2305.05661, 2405.17514, 2205.11558, 2011.13045, 2205.05666, 2403.15476, 1707.09627, 2401.16467, 2402.04858, 2410.20274, 2401.08623, 2312.08566 | Descargados y revisados; ShapeCoder Tabla 4, PLAD Tabla 2, CodeIt Tabla 2 con comparaciones | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf: 1806.07042, 2209.15153 (IDs adivinados) | Eran otros papers (no relacionados); descartados y borrados | no |
| 2026-11-22 | SV-1 | WebSearch extendido: wake-sleep/dreaming library LLM ARC 2024-2025 | 2603.25975, 2504.03048, 2411.02272 revisados; ninguno con ablacion de sueno | no |

<!-- sueno_vigilia · fase 1 · g3_imaginacion_log -->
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

<!-- sueno_vigilia · fase 1 · g4_continuo_log -->
| 2026-11-22 | SV-1 | papers/bazhenov2026src.txt (referencias, semilla) | Tadros 2022, Kubo 2025 (2508.14081), Robins 1995, Saxena 2022 | sí |
| 2026-11-22 | SV-1 | WebSearch: Tadros Sleep-like unsupervised replay SRC arXiv/bioRxiv/PMC | PMC9755223; PMC web bloqueado por recaptcha, texto vía Europe PMC REST fullTextXML | sí |
| 2026-11-22 | SV-1 | WebSearch: Brain-inspired replay van de Ven 2020 arXiv | sin arXiv; PMC7426273 (texto vía Europe PMC); Kim 2025 (2509.00047) | sí |
| 2026-11-22 | SV-1 | WebSearch: Wake-Sleep Consolidated Learning Sorrenti | arXiv 2401.08623; Dream2Learn 2603.01935 | sí |
| 2026-11-22 | SV-1 | WebSearch: Generative replay with feedback connections | arXiv 1809.10635 (sv no) | sí |
| 2026-11-22 | SV-1 | WebSearch: sleep-like replay SNN Krishnan Delanois Golden Bazhenov | 2410.16154; Golden 2022 PMC9674146 (no arXiv) | sí |
| 2026-11-22 | SV-1 | WebSearch: dreaming self-generated pseudo-rehearsal continual | Ketz 1903.02647, Atkinson 1812.02464, Pomponi 2007.02443 (los tres sv no) | sí |
| 2026-11-22 | SV-1 | WebSearch: Krishnan Biologically inspired sleep algorithm | arXiv 1908.02240 | sí |
| 2026-11-22 | SV-1 | WebSearch: FearNet Kemker Kanan | arXiv 1711.10563 (ya en g8_dosis.csv) | sí |
| 2026-11-22 | SV-1 | WebSearch: NREM REM continual learning generative replay | Robinson 2209.05245; Hayes 2104.04132 (revisión) ; González 2020 eLife PMC7440920 | sí |
| 2026-11-22 | SV-1 | WebSearch: Golden Sleep prevents catastrophic forgetting SNN | PLoS CB e1010628, PMC9674146 | sí |
| 2026-11-22 | SV-1 | WebSearch: sleep-inspired consolidation 2024 2025 | BrainCL 2504.14727; Kubo 2508.14081 | sí |
| 2026-11-22 | SV-1 | WebSearch: Robinson multiple sleep mechanisms arXiv id | 2209.05245 | sí |
| 2026-11-22 | SV-1 | WebSearch: LLM sleep dreaming continual 2025 2026 | Behrouz 2606.03979 (ya calibrado, otro grupo), MyGO 2508.21296 (retirado, sin PDF), SCM 2604.20943 (no revisado, lenguaje) | sí |
| 2026-11-22 | SV-1 | curl pmc.ncbi.nlm.nih.gov/articles/PMC9755223/pdf; link.springer.com; par.nsf.gov; escholarship | recaptcha o 403 de proxy; no se eludió | no |
| 2026-11-22 | SV-1 | Robins 1995 (Connection Science) | sin texto accesible (sin_texto) | no |

<!-- sueno_vigilia · fase 1 · g5_neuro_log -->
| 2026-11-22 | SV-1 | WebSearch: Deperrois PAD eLife 2022 | eLife 76384, arXiv 2109.04261 | sí |
| 2026-11-22 | SV-1 | WebSearch: Spens Burgess biorxiv | DOI localizado; texto no accesible (nature y bioRxiv bloqueados) | no |
| 2026-11-22 | SV-1 | WebSearch: Fachechi Agliari Barra dreaming | arXiv 1810.12217 | sí |
| 2026-11-22 | SV-1 | WebSearch: Tadros SRC / Bazhenov | SRC es de otro grupo; hallado Krishnan 2019 | sí |
| 2026-11-22 | SV-1 | WebSearch: Hoel overfitted brain | PMC8134940; sin experimentos propios | sí |
| 2026-11-22 | SV-1 | WebSearch: González 2020 eLife | PMC7440920 | sí |
| 2026-11-22 | SV-1 | WebSearch: Golden 2022 PLOS CB | PMC9674146 no descargable | no |
| 2026-11-22 | SV-1 | WebSearch: Singh Norman Schapiro PNAS | europepmc PMC9636926 | sí |
| 2026-11-22 | SV-1 | WebSearch: Daydreaming Hopfield | arXiv 2405.08777 | sí |
| 2026-11-22 | SV-1 | WebSearch: Hebbian unlearning/dreaming Hopfield | 1812.09077, 2308.01421, 2201.00032, 2603.09384 | sí |
| 2026-11-22 | SV-1 | WebSearch: Deperrois sucesores | solo reseña 2023 (no entra); sin sucesor con experimentos | no |
| 2026-11-22 | SV-1 | WebSearch: NREM REM generalización transferencia | Krishnan 2019, Sorrenti 2024 | sí |
| 2026-11-22 | SV-1 | WebSearch: CLS sleep replay simulación | Liu 2024 TEACH, Singh 2022 | sí |
| 2026-11-22 | SV-1 | WebSearch: sleep replay forgetting NREM REM arXiv | Tadros 2022 multiple sleep, BrainCL, Kubo, Not Just After One | sí |
| 2026-11-22 | SV-1 | WebSearch: overfitted brain test | LLM dream 2026 | sí |
| 2026-11-22 | SV-1 | WebSearch: wake-sleep spiking STDP | SESLR, sleep homeostatic, Capone dreaming | sí |
| 2026-11-22 | SV-1 | arxiv.org/pdf descargas y pdftotext (14 papers) | texto verificado | sí |
| 2026-11-22 | SV-1 | pmc.ncbi.nlm.nih.gov y europepmc XML (Hoel, González, Deperrois, Singh, Liu) | texto obtenido; PMC dio reCAPTCHA en Golden y Spens | sí |
| 2026-11-22 | SV-1 | biorxiv.org PDF Spens | bloqueado; no se insistió | no |
| 2026-11-22 | SV-1 | Hopfield, Feinstein, Palmer 1983 (PNAS) | no buscado directamente: PNAS fuera de las fuentes accesibles; sin fila | no |

<!-- sueno_vigilia · fase 1 · g6_llm_log -->
| 2026-11-22 | SV-1 | Referencias de behrouz2026llmsleep (papers/behrouz2026llmsleep.txt, refs y App. A.3-A.4) | Lin 2025 (sleep-time compute) útil; las obras OPSD que cita no se encuadran como sueño | sí |
| 2026-11-22 | SV-1 | WebSearch: LLM sleep phase consolidation memory into weights dreaming | Lee 2026 (2605.26099); Google blog = Behrouz | sí |
| 2026-11-22 | SV-1 | WebSearch: DreamGym scaling agent learning via experience synthesis | DreamGym 2511.03773 | sí |
| 2026-11-22 | SV-1 | WebSearch: wake-sleep LLM agent library learning dreaming abstraction | DreamProver 2604.26311, Balogh 2603.25975, Auto-Dreamer, dream layer 2601.06115 | sí |
| 2026-11-22 | SV-1 | WebSearch: sleep-like continual learning LLM replay sleep phase | SleepGate 2603.14517, SCM 2604.20943, Discovery by Dreaming 2607.16256 | sí |
| 2026-11-22 | SV-1 | WebSearch: cites Language Models Need Sleep Behrouz Hope | Sin citantes nuevos; confirma que Lee 2026 es otro paper | no |
| 2026-11-22 | SV-1 | WebSearch: Auto-Dreamer offline consolidator language-agent memory | Auto-Dreamer 2605.20616, MemDream 2609.34545 | sí |
| 2026-11-22 | SV-1 | WebSearch: sleep-time compute LLM agents offline 2026 | IdleSpec 2605.22154 (no entra: baseline Sleep-time Compute) | sí |
| 2026-11-22 | SV-1 | WebSearch: LLM agent dreaming world model imagined rollouts | DynaWeb 2601.22149, Imagine-then-Plan 2601.08955 (no es sueño) | sí |
| 2026-11-22 | SV-1 | WebSearch: wake-sleep LLM program synthesis fine-tune on dreams | Lilo 2310.19791 (ya en g2), Ellis 2023 2306.02797 (solo baseline) | sí |
| 2026-11-22 | SV-1 | WebSearch: sleep phase LLM self-generated synthetic data (extended) | Solo reaparecen Behrouz y Lee | no |
| 2026-11-22 | SV-1 | WebSearch: LLM agent dream phase skill library | LRLL 2406.18746; DreamPhase (ICLR 2026, sin arXiv) | sí |
| 2026-11-22 | SV-1 | WebSearch: complementary learning systems LLM replay LoRA sleep | Dennis 2605.24657, EVAF 2606.29916 (no entran) | sí |
| 2026-11-22 | SV-1 | WebSearch: wake-sleep LLM reasoning hypotheses induction library | DreamProver, Lilo; DreamLog sin arXiv (no verificado) | sí |
| 2026-11-22 | SV-1 | WebSearch: DreamPhase arXiv | Sin arXiv; sin_texto | no |
| 2026-11-22 | SV-1 | arxiv.org/pdf de los 21 candidatos (curl + pdftotext) | 21 PDFs y .txt en papers/ | sí |
| 2026-11-22 | SV-1 | bazhenov 2606.08447 (Sleep-inspired replay) | Es SRC en MNIST, no LLM: descartado de g6 | no |

<!-- sueno_vigilia · fase 1 · g7_replay_rl_log -->
| 2026-11-22 | SV-1 | WebSearch: RL agent sleep phase offline consolidation dreaming catastrophic forgetting | Daniels 2022 (wake-sleep GR), Roscow 2021, Sleeping Robots 2026, SIESTA (no RL, otro grupo) | sí |
| 2026-11-22 | SV-1 | WebSearch: generative replay hippocampal RL imagined trajectories sleep | Diekmann 2023 y eLife 99931 (PDF no descargable), Wittkuhn review; nada nuevo con texto | no |
| 2026-11-22 | SV-1 | WebSearch: REM-like replay novel trajectories RL dreaming | Franceschelli 2024, Spens 2025 (NeurIPS) | sí |
| 2026-11-22 | SV-1 | api.crossref.org (hippocampal replay sleep RL dreaming) | host no resuelve en la sesión | no |
| 2026-11-22 | SV-1 | WebSearch: continual state representation generative replay | Caselles-Dupré 2018, S-TRIGGER 2019 | sí |
| 2026-11-22 | SV-1 | WebSearch: sleep phase deep RL world model hippocampus replay distillation lifelong | Daniels 2022, Spens 2025, Hayes 2021 (revisión) | sí |
| 2026-11-22 | SV-1 | WebSearch: Mattar Daw 2018 prioritized memory access | solo resúmenes; PMC6203620 devuelve captcha, no se eludió; sin_texto | no |
| 2026-11-22 | SV-1 | WebSearch: agent dreaming offline imagined rollouts episodic memory | Nijjer 2026 (dream rehearsal), Phasor Agents 2026, Imagined Autocurricula 2025, GAIRL 2019 | sí |
| 2026-11-22 | SV-1 | arxiv.org PDFs (Dreamer, V2, V3, World Models, SimPLe, MBPO, IRIS, DIAMOND, DayDreamer, Okada, Atkinson, Kessler) | descargados y revisados con pdftotext | sí |
| 2026-11-22 | SV-1 | pmc.ncbi.nlm.nih.gov / WebFetch PMC6203620 | captcha / host no permitido; sin texto de Mattar & Daw | no |

<!-- sueno_vigilia · fase 1 · g8_dosis_log -->
| 2026-11-22 | SV-1 | corpus/corpus.csv grep mbpo/janner/steve/m2ac/dyna | solo PlaNet; ningún solape | sí |
| 2026-11-22 | SV-1 | parcial/*.csv (g3_imaginacion) | carpeta vacía, no hay CSV de otros grupos; solape posible de DMVE con g3 | sí |
| 2026-11-22 | SV-1 | arxiv PDFs: 1906.08253, 1803.00101, 1807.01675, 2007.01995, 2010.04893, 1802.10592, 1906.05243 | descargados y leídos (figuras/ablaciones) | sí |
| 2026-11-22 | SV-1 | arxiv PDFs: 2303.06614, 2005.13239, 2005.05951, 2102.08363, 2005.08068, 1801.06176, 1906.07791 | descargados y leídos | sí |
| 2026-11-22 | SV-1 | arxiv PDFs: 1909.03329, 1711.10563, 2403.01244, 1812.09111, 1809.02058 | descargados y leídos | sí |
| 2026-11-22 | SV-1 | WebSearch: Is Model Ensemble Necessary Lipschitz | arXiv 2302.01244 | sí |
| 2026-11-22 | SV-1 | WebSearch: dynamic horizon model-based value expansion | arXiv 2009.09593 y 2203.14660 | sí |
| 2026-11-22 | SV-1 | WebSearch: Dyna-style imperfect models | arXiv 2006.04363, 2007.02418 | sí |
| 2026-11-22 | SV-1 | WebSearch: Brain-inspired replay van de Ven | sin arXiv (Nature Commun. 2020, PMC7426273); no revisado | no |
| 2026-11-22 | SV-1 | arxiv.org/pdf/2001.00689 (intento de ID BIR) | era otro paper; borrado | no |
