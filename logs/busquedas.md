# Registro de búsquedas

Cada fila es una búsqueda (web, arXiv, Semantic Scholar, lista de citas, etc.).
«Útil» = aportó al menos un paper candidato al corpus.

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
