# Combinaciones por paper

Generado por `hipercubo/listas.py` desde `hipercubo/condiciones.csv`. Bits en orden 1 Capacidad · 2 Geometría · 3 Pérdida · 4 Modos · 5 Redondeo · 6 Identidad. «?» = el paper no permite decidir ese bit. Entre paréntesis, cuántas condiciones del paper caen en ese vector.

| Paper | Dominio | Locus | Vectores firmes | Vectores con «?» |
|---|---|---|---|---|
| **alemi2017vib** — Deep Variational Information Bottleneck | representaciones latentes / compresión de información | representacion | `000000`, `100000` | — |
| **assran2023ijepa** — Self-Supervised Learning from Images with a Joint-Embedding Predictive | JEPA / autosupervisado | representacion | `000000` (2) | — |
| **baek2025discretejepa** — Discrete JEPA: Learning Discrete Token Representations without Reconst | JEPA / autosupervisado | representacion | `000000` (3) | `111?10`, `1?1?10` |
| **baevski2019effectiveness** — Effectiveness of Self-Supervised Pre-Training for Speech Recognition | habla autosupervisada | tokens_entrada | `000000` | `1?0010` |
| **baevski2020wav2vec2** — wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Repres | audio / autosupervisado | entrada_contexto, objetivo | `000000` (2), `100010` (2) | — |
| **boduljak2025vfmf** — VFMF: World Modeling by Forecasting Vision Foundation Model Features | modelos del mundo / predicción de features | estado | `000000` (3), `000100` (2) | — |
| **bruce2024genie** — Genie: Generative Interactive Environments | acciones latentes / video | accion, tokens_entrada | `000000`, `100010` | `11?010` |
| **bu2025laof** — LAOF: Robust Latent Action Learning with Optical Flow Constraints | acciones latentes / RL e imitación | accion | `000000` | `?00010` |
| **caron2020swav** — Unsupervised Learning of Visual Features by Contrasting Cluster Assign | autosupervisado | objetivo | `111010` | `?11?00` |
| **caron2021dino** — Emerging Properties in Self-Supervised Vision Transformers (DINO) | autosupervisado | representacion | `000000` | `?11?00`, `?11?10` |
| **chen2025softvq** — SoftVQ-VAE: Efficient 1-Dimensional Continuous Tokenizer | generación de imágenes (tokenizadores) | tokens_imagen | `000100` (2) | `0001?0`, `?001?0` |
| **cohen2025simulus** — Simulus: Combining Improvements in Sample-Efficient World Model Agents | RL basado en modelo (Atari 100K; DMC; Craftax) | objetivo | `000000`, `001000` | — |
| **czech2021mcgs** — Monte-Carlo Graph Search for AlphaZero | búsqueda y planificación | estado | — | `?000?0`, `?000?1` |
| **dhariwal2020jukebox** — Jukebox: A Generative Model for Music | audio | tokens_audio | `000000`, `100010` (2) | — |
| **energymlip2025** — From Regression to Classification: Exploring the Benefits of Categoric | potenciales interatómicos (UMA) | objetivo | `000000`, `001000` (4) | — |
| **fan2024fluid** — Fluid: Scaling Autoregressive Text-to-image Generative Models with Con | generación de imágenes (AR) | tokens_imagen | `000100` (2), `111110` (2) | — |
| **farebrother2024** — Stop Regressing: Training Value Functions via Classification for Scala | RL sin modelo | objetivo | `000000` (2), `001000` (4) | — |
| **fifty2025rotation** — Restructuring Vector Quantization with the Rotation Trick | tokenizadores | tokens_imagen | `100010` (2) | — |
| **fu2018dorn** — Deep Ordinal Regression Network for Monocular Depth Estimation | estimación monocular de profundidad | objetivo | `000000`, `001000` | — |
| **garrido2026** — Learning Latent Action World Models In The Wild | acciones latentes / video | accion | `000000` (2), `100000` (2), `100010` | — |
| **ghahremani2018age** — End-to-End Deep Neural Network Age Estimation | estimación de edad desde voz | objetivo | `000000`, `001000` | — |
| **gilles2021home** — HOME: Heatmap Output for future Motion Estimation | predicción multimodal de trayectorias (Argoverse) | objetivo | — | `00?100` |
| **girase2021loki** — LOKI: Long Term and Key Intentions for Trajectory Prediction | predicción multimodal de trayectorias (vehículos y peatones) | objetivo | — | `00?100` |
| **guo2021softthenhard** — Soft then Hard: Rethinking the Quantization in Neural Image Compressio | compresión neuronal de imágenes | tokens_imagen | `100000`, `100010` | — |
| **hafner2021dreamerv2** — Mastering Atari with Discrete World Models (DreamerV2) | RL basado en modelo | estado | `000000`, `111110` (2) | — |
| **hafner2025dreamerv3** — Mastering Diverse Domains through World Models (DreamerV3) | RL basado en modelo | objetivo | `000000`, `001000` | — |
| **hansen2024tdmpc2** — TD-MPC2: Scalable, Robust World Models for Continuous Control | RL basado en modelo | estado, objetivo | `000000` (2), `001000` | `?10000` (2) |
| **hauri2021** — Multi-Modal Trajectory Prediction of NBA Players | predicción multimodal de trayectorias (NBA) | objetivo | `000000`, `000100` | — |
| **imani2018** — Improving Regression Performance with Distributional Losses | regresión supervisada | objetivo | `000000` (2) | `?00000`, `?01000` (3) |
| **imani2024histloss** — Investigating the Histogram Loss in Regression | regresión supervisada (tabular) y RL (Atari) | objetivo | `000000` (3), `001000` (3) | — |
| **li2024mar** — Autoregressive Image Generation without Vector Quantization | generación de imágenes | tokens_imagen | `000100` | `?001?0`, `??1110` |
| **li2026dreamersac** — Dreamer-SAC: Off-Policy Learning in Latent World Models for Sample-Eff | RL basado en modelo (conducción) | estado | `000000`, `111110` | — |
| **liang2025clam** — CLAM: Continuous Latent Action Models for Robot Learning from Unlabele | acciones latentes / robótica | accion | `000000` (4) | `????10` (3) |
| **lin2026ifsq** — iFSQ: Improving FSQ for Image Generation with 1 Line of Code | generación de imágenes (tokenizadores) | tokens_imagen | `000100`, `011110` (3), `111110` (5) | `0001?0` (2), `1001?0` (2), `?001?0` (2), `?11110` |
| **lin2026latentactionsupervision** — From Pixels to Tokens: A Systematic Study of Latent Action Supervision | acciones latentes / VLA | objetivo | `000000` (3), `101000` (2) | — |
| **liu2023etmvsnet** — When Epipolar Constraint Meets Non-Local Operators in Multi-View Stere | profundidad estéreo multi-vista | objetivo | `000000`, `001000` | — |
| **lpwm2026** — LpWM: A Case for Sparse Representations in World Models | JEPA / planificación | estado | `000000` (2), `100000` (2) | — |
| **macfarlane2026nli** — Gradient-Based Program Synthesis with Neurally Interpreted Languages | síntesis de programas | estado_interprete, programa | `000000` | `110?00` (4), `1?0?00`, `?10?00` (2), `??0?00`, `??0??0`, `?????0` |
| **makhzani2013ksparse** — k-Sparse Autoencoders | representaciones dispersas | representacion | `000000`, `100000` | — |
| **mao2022** — Discrete Representations Strengthen Vision Transformer Robustness | visión / robustez | tokens_entrada | `000000` (2) | `1?0010`, `??00?0` |
| **mentzer2024fsq** — Finite Scalar Quantization: VQ-VAE Made Simple | tokenizadores | tokens_etiqueta, tokens_imagen | `111110` (4) | — |
| **meo2025gitstorm** — Masked Generative Priors Improve World Models Sequence Modelling Capab | RL basado en modelo (Atari 100k; DMC) | estado | `111110` | `1?????` |
| **meyer2024** — Harnessing Discrete Representations for Continual Reinforcement Learni | RL basado en modelo | estado | `000000`, `000100`, `100000`, `100100`, `110010`, `111110` | `1001?0` |
| **nakhaei2026temporal** — Temporal Consistency Improves Generalization in Contextual Offline Met | RL basado en modelo (meta-RL offline; DMC; Meta-World) | estado, representacion_tarea | `000000` (5) | `?00010`, `??0000` (2), `??0??0` (2), `??1??0` |
| **nikulin2025lapdistractors** — Latent Action Learning Requires Supervision in the Presence of Distrac | acciones latentes / RL | accion | `000000` (2), `100010` (2) | — |
| **niu2016ordinalcnn** — Ordinal Regression With Multiple Output CNN for Age Estimation | estimación de edad | objetivo | `000000`, `001000` | — |
| **okada2022dreamingv2** — DreamingV2: Reinforcement Learning with Discrete World Models without  | RL basado en modelo (robot-arm; DMC) | estado | `000000` (2), `111110` (2) | — |
| **oord2017vqvae** — Neural Discrete Representation Learning | tokenizadores | estado | `000000` | `?00010`, `?????0` |
| **orbis2025** — Orbis: Overcoming Challenges of Long-Horizon Prediction in Driving Wor | modelos del mundo (conducción) | estado | `000100` | `111?10` |
| **pan2021fta** — Fuzzy Tiling Activations: A Simple Approach to Learning Sparse Represe | RL sin modelo | observacion_entrada, representacion_oculta | `000000` (4), `100000`, `110010` | — |
| **porcher2026flowwm** — Flow Matching in Feature Space for Stochastic World Modeling | modelos del mundo / predicción de features | estado | `000000` (2), `000100` (5) | — |
| **scannell2025dcwm** — Discrete Codebook World Models for Continuous Control | RL basado en modelo | estado | `000000` (2), `000100`, `101110` (3), `111110` | `1000?0`, `1010?0`, `10?110`, `10?1?0`, `10???0`, `11???0`, `?00000` (2) |
| **schmidt2024lapo** — Learning to Act without Actions (LAPO) | acciones latentes / RL | accion | `000000`, `100010` | — |
| **smap2026** — Semantic-Aware Prefix Learning for Token-Efficient Image Generation | generación de imágenes (tokenizadores) | tokens_imagen | `000000`, `000100`, `100010` | `1??110`, `?000?0`, `?001?0` |
| **song2025decodingreg** — Decoding-based Regression | regresión tabular / series | objetivo | `000000`, `000100` | `?011?0`, `?01??0`, `?11010` (2), `?111?0` (2) |
| **song2026mopjepa** — Branch-JEPA: Finite-Support Predictive Distributions for JEPA World Mo | JEPA / modelos del mundo | estado | `000000`, `000100` (7) | `000?00` |
| **startclassifying2026** — Start Classifying: Categorical Critics for LLM Reinforcement Learning | RL para LLM (razonamiento) | objetivo | `000000`, `001000` (6) | — |
| **supports2026** — Learning the Supports for Categorical Critic in Reinforcement Learning | RL (DM Control) | objetivo | `000000`, `001000` (5) | — |
| **tang2017simhash** — #Exploration: A Study of Count-Based Exploration for Deep Reinforcemen | RL exploración | clave_conteo | `000000`, `100001` (3) | — |
| **tang2021socialcollapse** — Exploring Social Posterior Collapse in Variational Autoencoder for Int | predicción de trayectorias multiagente (Argoverse) | objetivo | `000100` | — |
| **wan2023socs** — SOCS: Semantically-Aware Object Coordinate Space for Category-Level 6D | estimación de pose 6D de objetos | objetivo | `000000`, `001000` | — |
| **wang2018hcrnet** — HCR-Net: A Hybrid of Classification and Regression Network for Object  | estimación de pose 3D de objetos | objetivo | `000000`, `001000` | — |
| **wang2024ad3** — AD3: Implicit Action is the Key for World Models to Distinguish the Di | RL basado en modelo / distractores | accion | `100010` | `110?10` |
| **wang2024comparativestudyspeech** — A Comparative Study of Discrete Speech Tokens for Semantic-Related Tas | representaciones de habla | tokens_entrada | — | `1?0010`, `1?0011` |
| **wang2025speechdisc** — Speech Discrete Tokens or Continuous Features? A Comparative Analysis  | habla (SpeechLLM) | tokens_entrada | `000000`, `110011` | — |
| **wang2026highfreqlatent** — Learning High-Frequency Continuous Action Chunks in Latent Space | acciones / robótica | accion | `000000` | `???0?0` |
| **wong2026probdream** — Probabilistic Dreaming for World Models | RL basado en modelo (MPE SimpleTag) | estado | `000000`, `000100` (2) | — |
| **xing2017diagnosing** — Diagnosing deep learning models for high accuracy age estimation from  | estimación de edad | objetivo | `000000`, `001000` | — |
| **xu2025gaussianq** — Training-Free Vector Quantization via Gaussian VAEs | compresión/tokenizadores de imagen | tokens_imagen | `000000` (2), `100000`, `100010` (7) | — |
| **ye2023misc** — Bootstrap Motion Forecasting With Self-Consistent Constraints | predicción multimodal de trayectorias (Argoverse) | objetivo | — | `00?100` |
| **yu2022vitvqgan** — Vector-quantized Image Modeling with Improved VQGAN | tokenizadores | tokens_imagen | `100010` (9) | — |
| **yu2024magvit2** — Language Model Beats Diffusion: Tokenizer is Key to Visual Generation  | tokenizadores | tokens_imagen | `111110` (2) | `?00010` (3), `?11110` (2) |
| **yu2024multitask** — Towards Multi-Task Multi-Modal Models: A Video Generative Perspective | generación de video/imagen (tokenizadores) | tokens_imagen | `111110` | `11?110`, `1?1110` (2), `?11110` |
| **zeghidour2021soundstream** — SoundStream: An End-to-End Neural Audio Codec | audio | tokens_audio | `100010` (3) | — |
| **zeng2021lanercnn** — LaneRCNN: Distributed Representations for Graph-Centric Motion Forecas | predicción multimodal de trayectorias (Argoverse) | objetivo | — | `00?100` |
| **zhang2024vfclass** — Is Value Functions Estimation with Classification Plug-and-play for Of | RL offline | objetivo | `000000` (3), `001000` (3) | — |
| **zhao2021tnt** — TNT: Target-driven Trajectory Prediction | predicción multimodal de trayectorias (Argoverse) | objetivo | `000000`, `000100` | — |
| **zhu2025contrec** — Diffusion Generative Recommendation with Continuous Tokens (ContRec) | recomendación generativa | preferencia_generada, tokens_entrada | `000100` (2) | `00?000`, `?00100` (2), `?0??10` (2) |
| **zou2026lossless** — Can Discrete Tokens Serve as Semantically Lossless Representations of  | VLM (comprensión visual) | tokens_entrada | `000000`, `110010` (2) | `?10010` (8) |

Total: 79 papers, 340 condiciones (101 con «?»).
