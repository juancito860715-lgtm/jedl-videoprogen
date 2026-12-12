# Reconstruir el archivo original

Las partes `auditoria_v1_1.json.001` a `.004` son el archivo
`auditoria_morfologia_relaciones_historico_v1_1.json` dividido byte a byte
(limite tecnico de subida por archivo). Nada fue modificado.

## Reconstruir (Linux/Mac/Colab)

```bash
cat auditoria_v1_1.json.001 auditoria_v1_1.json.002 auditoria_v1_1.json.003 auditoria_v1_1.json.004 > auditoria_morfologia_relaciones_historico_v1_1.json
sha256sum auditoria_morfologia_relaciones_historico_v1_1.json
```

## Verificacion

El hash esperado del archivo reconstruido es:

```
f6607e8838cb81b5ebe494b5f075275608da17303e90b36434719dc618039d96
```

Tamano esperado: 1,354,584 bytes.

Si el hash coincide, la copia del repositorio es identica al original.
Despues de reconstruir, correr `python verificar_firma.py` para auditar
tambien la firma interna del documento (ver FIRMA_Y_VERIFICACION.md).

## Estado de las partes

| Parte | Contenido aprox. |
|-------|------------------|
| .001  | bytes 1 - 383,318+acentos |
| .002  | bytes siguientes - 383,366+acentos |
| .003  | bytes siguientes - 383,293+acentos |
| .004  | resto del archivo |

Las diferencias de conteo en caracteres se deben a que los acentos ocupan
2 bytes en UTF-8 pero 1 posicion al leerse como texto.
