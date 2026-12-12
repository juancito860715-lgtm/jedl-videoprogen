# Investigación Charada: auditoría morfológica v1.1

Carpeta de archivo para la investigación estadística de la Charada (números 00-99).
Contiene el documento de auditoría morfológica/relacional/histórica producido por una
IA externa, su firma, y las herramientas para verificarlo de forma reproducible.

## Contenido
- `auditoria_morfologia_relaciones_historico_v1_1.json`: documento original (sin modificar).
- `verificar_firma.py`: script para recomputar las firmas SHA-256.
- `FIRMA_Y_VERIFICACION.md`: este documento con los resultados de la verificación.

## Verificación realizada (12 dic 2026)

### 1. Firma a nivel de archivo (VERIFICADA)
SHA-256 de los bytes exactos del archivo:

```
f6607e8838cb81b5ebe494b5f075275608da17303e90b36434719dc618039d96  auditoria_morfologia_relaciones_historico_v1_1.json
```

Cualquiera puede reproducirla con: `sha256sum auditoria_morfologia_relaciones_historico_v1_1.json`

### 2. Firma interna del documento (NO VERIFICADA, pendiente de entorno Python)
El documento declara en `integrity`:

```
sha256_excluding_integrity = d34441f1eb7567643fb8ba273b0d4ce4ff73cb5dd77137150bad49204e6de747
canonicalización = UTF-8 JSON, sort_keys=true, separators=(",",":"), ensure_ascii=false,
                   excluyendo solo el objeto integrity
```

Se intentó reproducirla con 3 canonicalizaciones estándar (jq -cS, -jS, -ajS) y NINGUNA
coincidió. Esto NO prueba manipulación: la herramienta original pudo serializar los
números o el Unicode de forma distinta. El script `verificar_firma.py` implementa
EXACTAMENTE la canonicalización declarada y debe ejecutarse en un Python real
(Colab o consola) para cerrar la cuestión.

### 3. Límites de alcance declarados por el propio documento
- `purpose`: "No predictivo". Este documento NO valida la tesis de predicción.
- `no_successor_predecessor_model: true`: excluye el análisis ayer→hoy.
- `validation.interpretation`: confirma integridad de fuentes y denominadores;
  "no equivale a validación lingüística experta".
- Banderas rojas internas reconocidas: `xlsx_byte_hash_matches_v1_3_record: false` y
  `current_library_curation_matches_wordnet_audit_input: false`.

### 4. Discrepancias de alcance pendientes de aclarar
- El documento audita 5.228 registros (2012-2026); el `historico.json` usado en los
  tests predictivos tiene 4.018 entradas.
- Falta incorporar el diccionario fuente (443 entradas, hoja SIGNIFICADOS) a este repo.

## Estado de la investigación predictiva (resumen)
- Ventaja del Top-15 en días descendentes: 21.61% (N=384) contra 15% del azar.
- VERIFICADO: replicó fuera de muestra (20.21% / 23.04% en mitades cronológicas) y
  sobrevivió a una prueba de permutación (p = 0.002).
- NO es explicación: perseguir números "calientes" (14.99%).
- Matiz honesto: entre 18.5% y 23% según el desempate de empates.
- Próximo paso: prueba directa en vivo (registro diario antes del sorteo).
