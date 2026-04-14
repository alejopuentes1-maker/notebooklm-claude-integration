# 📑 Índice de documentación - NotebookLM + Claude Code

## 🎯 Comienza aquí

1. **[COMIENZA_AQUI.md](./COMIENZA_AQUI.md)** ← **TÚ ESTÁS AQUÍ**
   - Instrucciones de 5 pasos
   - Casos de uso comunes
   - Solución de problemas

## 📖 Guías principales

2. **[QUICKSTART.md](./QUICKSTART.md)**
   - Guía rápida de 5 minutos
   - Resumen de características
   - Links útiles

3. **[SETUP_COMPLETE.md](./SETUP_COMPLETE.md)**
   - Instrucciones detalladas de setup
   - Configuración avanzada
   - Troubleshooting profundo

## 🔧 Documentación técnica

4. **[~/.claude/skills/notebooklm-sync/README.md](../skills/notebooklm-sync/README.md)**
   - Documentación completa
   - Instalación paso a paso
   - Todas las opciones disponibles

5. **[~/.claude/NOTEBOOKLM_INTEGRATION.md](../NOTEBOOKLM_INTEGRATION.md)**
   - Resumen ejecutivo
   - Estructura de archivos
   - Limitaciones y roadmap

## 📁 Archivos de configuración

### En esta carpeta
- `projects.json` - Mapa de proyectos → URLs de notebooks
- `syntheses/` - Síntesis generadas de sesiones

### En ~/.claude/skills/notebooklm-sync/
- `synthesize.py` - Genera síntesis
- `open_notebook.py` - Abre notebook
- `register_notebook.py` - Registra proyectos
- `simple_auth.py` - Autentica con Google

## 🚀 Flujo de trabajo recomendado

```
1. Leer: COMIENZA_AQUI.md (este archivo)
   ↓
2. Crear notebook en NotebookLM
   ↓
3. Ejecutar: register_notebook.py <URL>
   ↓
4. Usar: /notebooklm-sync bajo demanda
   ↓
5. Consultar: Hacer preguntas al notebook
```

## 📊 Estado actual

- ✅ Instalación completada
- ✅ Autenticación configurada
- ✅ Sistema listo para usar
- ⏳ Esperando: Crear primer notebook

## 🔗 Links importantes

- [NotebookLM oficial](https://notebooklm.google.com)
- [Skill en GitHub](https://github.com/PleasePrompto/notebooklm-skill)
- [Claude Code Docs](https://code.claude.com)

---

**¿Por dónde empiezo?**

→ Lee [COMIENZA_AQUI.md](./COMIENZA_AQUI.md) (2 min)
→ Luego ve a https://notebooklm.google.com (5 min)
→ Registra tu notebook (1 min)
→ ¡Listo! (0 min)

Total: ~8 minutos para estar 100% operacional.
