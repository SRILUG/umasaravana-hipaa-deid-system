def generate_report(results):

    report = {}

    for r in results:
        entity = r.entity_type
        report[entity] = report.get(entity, 0) + 1

    return report