# Ampliación 20 — pérdida categórica frente a regresión

Se revisaron comparaciones de fuentes primarias para tareas de edad, pose humana/objeto y profundidad. Inclusión requiere comparación numérica sobre el mismo locus que cambia la formulación de pérdida, según el bit 3 de la rúbrica. Todos los registros siguientes entran (`piezas=3`).

| 2026-11-22 | 1 | PDF primario de Xing et al., *Diagnosing deep learning models for high accuracy age estimation from a single image* | Tablas 3–4: clasificación NetOH frente a regresión NetMAE, Morph II MAE 3.87 vs 3.40; WebFace 6.67 vs 6.12; arquitectura base común. | sí |
| 2026-11-22 | 1 | CVPR Open Access, Niu et al., *Ordinal Regression With Multiple Output CNN for Age Estimation* | Tabla 2 y §5.3: ablación OR-CNN (ordinal) vs MR-CNN (L2), MORPH II MAE 3.27 vs 3.42 y AFAD 3.34 vs 3.51; preserva capas convolucionales. | sí |
| 2026-11-22 | 1 | ISCA Archive, Ghahremani et al., *End-to-End Deep Neural Network Age Estimation* | Tabla 2: misma x-vector; clasificación CE MAE 5.1, regresión MAE 11.9, combinación 4.9 en SRE08→SRE10. | sí |
| 2026-11-22 | 1 | CVPR Open Access, Fu et al., *Deep Ordinal Regression Network for Monocular Depth Estimation* (DORN) | Tabla 5 y §4.2.1: MSE continuo (regresión) vs MCC-UD (clasificación multiclase) en KITTI; Abs Rel 0.109 vs 0.093, RMSE 3.660 vs 3.438. Se sustituye FasterPose: su RCE supervisa valores heatmap continuos, así que no garantiza cambio del bit 3. | sí |
| 2026-11-22 | 1 | IJCAI Open Access, Wang et al., *HCR-Net* | Verificados autor e identificador: primer autor Zairan Wang, ID `wang2018hcrnet`. Tabla 1 y §4.3 comparan CLS/CE y REG/Euclidiana para orientación: mAcc 0.77 vs 0.75 y error angular mediano 12.9° vs 14.3°; las cabezas por eje son la variante aislada descrita en el texto. | sí |
| 2026-11-22 | 1 | ICCV Open Access, Wan et al., *SOCS* | Tabla 5: clasificación de coordenadas con 128 bins vs baseline de regresión; IoU75 0.75 vs 0.69, 5°2cm 0.49 vs 0.43, 10°2cm 0.72 vs 0.66. | sí |
| 2026-11-22 | 1 | ICCV Open Access, Liu et al., *When Epipolar Constraint Meets Non-Local Operators in Multi-View Stereo* y suplemento oficial | Suplemento Tabla A5/§C.3: CE sobre bins de profundidad vs regresión L1, ET-MVSNet en DTU, error global 0.291 vs 0.306 mm. | sí |
| 2026-11-22 | 1 | Búsqueda local de duplicados en corpus/semillas y logs previos por títulos, apellidos e IDs | No aparecen los siete IDs ni títulos en el corpus previo; selección nueva respecto de la semilla y los CSV parciales existentes. | sí |

## Fuentes y precisión de las comparaciones

- [Xing et al. (2017), PDF de Pattern Recognition](https://kli-casia.github.io/static/report/Diagnosing.pdf), Tablas 3–4, pp. 111–112.
- [Niu et al. (CVPR 2016), PDF oficial](https://www.cv-foundation.org/openaccess/content_cvpr_2016/papers/Niu_Ordinal_Regression_With_CVPR_2016_paper.pdf), Tabla 2 y §5.3.
- [Ghahremani et al. (Interspeech 2018), PDF ISCA](https://www.isca-archive.org/interspeech_2018/ghahremani18b_interspeech.pdf), Tabla 2.
- [Fu et al. (CVPR 2018), PDF oficial](https://openaccess.thecvf.com/content_cvpr_2018/papers/Fu_Deep_Ordinal_Regression_CVPR_2018_paper.pdf), Tabla 5 y §4.2.1.
- [Wang et al. (IJCAI 2018), PDF oficial](https://ijcai.org/Proceedings/2018/0141.pdf), Tabla 1 y §4.3. La página oficial identifica a Zairan Wang como primer autor.
- [Wan et al. (ICCV 2023), PDF oficial](https://openaccess.thecvf.com/content/ICCV2023/papers/Wan_SOCS_Semantically-Aware_Object_Coordinate_Space_for_Category-Level_6D_Object_Pose_ICCV_2023_paper.pdf), Tabla 5 y §4.5.
- [Liu et al. (ICCV 2023), PDF oficial](https://openaccess.thecvf.com/content/ICCV2023/papers/Liu_When_Epipolar_Constraint_Meets_Non-Local_Operators_in_Multi-View_Stereo_ICCV_2023_paper.pdf), suplemento oficial [Tabla A5 y §C.3](https://openaccess.thecvf.com/content/ICCV2023/supplemental/Liu_When_Epipolar_Constraint_ICCV_2023_supplemental.pdf).

Nota de criterio: la literatura suele llamar *regresión ordinal* a objetivos que siguen siendo clasificación binaria/categórica; Niu et al. describe explícitamente su transformación en subproblemas de clasificación y la contrasta con L2. DORN ofrece una comparación más directa entre regresión MSE continua y clasificación multiclase discretizada, con cifras en Tabla 5. En HCR-Net, el primer autor es Zairan Wang (por eso el ID es `wang2018hcrnet`); CLS/REG son condiciones del contraste de orientación y el paper informa tanto pérdidas como cifras en Tabla 1. En SOCS se conserva el locus de coordenadas del objeto, y en ET-MVSNet el locus de profundidad.
