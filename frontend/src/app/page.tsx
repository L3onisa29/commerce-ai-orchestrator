export default function Home() {
  return (
    <main className="min-h-screen bg-[radial-gradient(circle_at_top_left,_rgba(251,191,36,0.28),_transparent_28%),linear-gradient(160deg,_#111827_0%,_#1f2937_45%,_#0f172a_100%)] text-slate-50">
      <section className="mx-auto flex min-h-screen max-w-6xl flex-col justify-center gap-10 px-6 py-16">
        <div className="space-y-4">
          <p className="text-sm font-semibold uppercase tracking-[0.3em] text-amber-300">
            Commerce AI Orchestrator
          </p>
          <h1 className="max-w-4xl text-5xl font-semibold tracking-tight sm:text-7xl">
            iBPA per e-commerce con workflow agentici, task asincroni e API operative.
          </h1>
          <p className="max-w-2xl text-lg text-slate-300">
            Placeholder frontend del progetto. Lo sviluppo funzionale verrà
            completato separatamente: qui c&apos;&egrave; solo il guscio iniziale
            per dashboard, monitoring e trigger dei workflow.
          </p>
        </div>

        <div className="grid gap-4 md:grid-cols-3">
          {[
            ["Workflow", "LangGraph + LangChain per product ingest e automazioni."],
            ["Backend", "Django REST Framework, Celery, Redis e PostgreSQL."],
            ["Logs", "MongoDB dedicato a metadati e osservabilit\u00e0 dei flussi."],
          ].map(([title, body]) => (
            <article
              key={title}
              className="rounded-3xl border border-white/10 bg-white/5 p-6 backdrop-blur"
            >
              <h2 className="text-xl font-medium">{title}</h2>
              <p className="mt-3 text-sm leading-6 text-slate-300">{body}</p>
            </article>
          ))}
        </div>

        <div className="rounded-3xl border border-amber-300/20 bg-amber-300/10 p-6 text-sm text-amber-100">
          API di riferimento iniziali: <code className="rounded bg-black/20 px-2 py-1">GET /api/v1/health/</code> e{" "}
          <code className="rounded bg-black/20 px-2 py-1">POST /api/v1/workflows/product-ingest/</code>.
        </div>
      </section>
    </main>
  );
}
