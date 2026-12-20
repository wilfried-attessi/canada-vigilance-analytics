"""Count reports and records separately using a synthetic one-to-many example."""
from collections import Counter, defaultdict


def summarize(reports, products, reactions, cohort=None):
    reports = list(reports)
    universe = set(reports)
    if None in universe or len(universe) != len(reports):
        raise ValueError('Expected one non-null ID per report')
    selected = universe if cohort is None else set(cohort)
    if not selected <= universe:
        raise ValueError('Unknown report in selection')

    def restricted(records):
        for report, value in records:
            if report not in universe:
                raise ValueError('Orphan child row')
            if report in selected:
                yield report, value

    records = Counter()
    by_product = defaultdict(set)
    for report, product in restricted(products):
        by_product[product].add(report)
        records[product] += 1
    reaction_counts = Counter(value for _,value in restricted(reactions))
    return {
        'reports':len(selected),
        'product_rows':sum(records.values()),
        'reaction_rows':sum(reaction_counts.values()),
        'by_product':{name:{'reports':len(ids),'rows':records[name]}
                      for name,ids in sorted(by_product.items())},
        'by_reaction':dict(reaction_counts),
    }


if __name__ == '__main__':
    from pprint import pprint
    # Joining these children on the report would produce six rows.
    pprint(summarize([1],[(1,'A'),(1,'B')],[(1,'X'),(1,'Y'),(1,'Z')]))
