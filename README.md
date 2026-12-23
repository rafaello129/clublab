# ClubLab

**Hands-on software architecture and incident troubleshooting for programming clubs and classrooms.**

[Español](#español) · [Roadmap](docs/ROADMAP.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

> Early development: the pedagogical design and Python operational control plane are available. The full web application, database bootstrap and runnable container infrastructure are not yet implemented. No stable release or classroom deployment has been verified.

## English

ClubLab is designed as a 120-minute, team-based learning experience: observe, hypothesize, test, collect evidence and explain. The planned architecture uses React, NestJS, PostgreSQL and isolated Docker environments. Students investigate controlled incidents without access to the host Docker daemon.

### Explore the current repository

- [Pedagogical and technical documentation](docs/README.md)
- [Operational CLI](scripts/clublabctl/README.md)
- [Tests](tests/README.md)
- [Development roadmap](docs/ROADMAP.md)

The full lab is not installable yet. To inspect the operational tests, clone the repository and use Python 3:

```sh
git clone https://github.com/rafaello129/clublab.git
cd clublab
python -m unittest discover -s tests/operation
```

This command is a proposed local check, not a verified deployment.

## Español

Laboratorio práctico de arquitectura de software para clubes de programación y aulas. Propone sesiones de 120 minutos con investigación de incidentes controlados, roles rotativos y entornos aislados.

## Estado del proyecto

| Fase original | Estado |
|---|---|
| 0–3 | Auditoría y diseño completados; seguridad empírica pendiente |
| 4 | Diseño de aplicación completado; implementación pendiente |
| 5 | Diseño y control plane implementados; validación real pendiente |
| 6 | Diseño de roles completado; validación empírica pendiente |
| 7–11 | Materiales, ensayo, ejecución y evolución pendientes |

Consulta el [roadmap](docs/ROADMAP.md) para el detalle. No uses infraestructura productiva ni datos reales. El acceso a Docker del host debe quedar fuera del alcance de los alumnos.

## License / Licencia

Pending maintainer approval. Public visibility does not grant an open-source license. / Pendiente de aprobación del titular; la visibilidad pública no concede una licencia de código abierto.
