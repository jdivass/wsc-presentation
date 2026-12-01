"""Render semantic, accessible SVG illustrations into the static Reveal deck."""
from . import context, strategy, testing, results


def render_all(result_data, experiment_data):
    rows = result_data['rows']
    summaries = result_data['summaries']
    figures = {name.replace('_', '-'): getattr(context, name)() for name in [
        'welcome', 'challenge', 'observations', 'loss', 'starting_point', 'principles', 'architecture', 'versions']}
    figures.update({name: getattr(strategy, name)() for name in [
        'understanding', 'detours', 'prediction', 'routing', 'replanning', 'berths', 'spacing', 'recovery']})
    figures.update({
        'bench': testing.bench(),
        'method': testing.method(),
        'experiments': testing.experiments(rows, experiment_data),
        'accepted': testing.accepted(rows, experiment_data),
        'reference-results': results.reference(rows),
        'scenario-results': results.scenarios(rows),
        'summary': results.all_runs(rows, summaries),
        'common-results': results.common(summaries),
        'robust-results': results.robust(summaries),
        'lessons': results.lessons(),
        'limitations': results.limitations(),
        'next-steps': results.next_steps(),
        'closing': results.closing(),
    })
    return figures
