![SecureAI MedGenomics · FastAPI · XGBoost · Grafana](.github/cover.png)

# SecureAI MedGenomics

A university software prototype for exploring how a sensitive analysis interface handles access, monitoring and the lifetime of uploaded files. The project brings a web client, a Python API and monitoring dashboards into one application.

> **Scope** — This is a classroom demonstration for synthetic data. It has no clinical validation or independent compliance assessment. Keep personal and patient records out of the demo.

## A tour of the application

| Area | What to inspect |
| :--- | :--- |
| [Web client](frontend/) | How a user interacts with the interface and sees processing status. |
| [Application service](backend/) | How the service separates request handling from the rest of the application. |
| [Monitoring](grafana/) | The dashboard configuration for observing service activity. |
| [System overview](SYSTEM_EXECUTION_FLOW.md) | The relationships between the application components. |

## Design questions

- Which actions should leave an audit record?
- How should the interface communicate what happens to an uploaded file?
- What can an operator learn from a dashboard without exposing the underlying data?

The [security design notes](SECURITY_EXPLANATION.md) explain the intended controls. The project documentation describes design goals and development snapshots. Validate those assumptions separately before considering any use beyond coursework.

## License

See the [repository license](LICENSE).

---

[More projects by Kareem Elghetany](https://github.com/Kareem123mm)

