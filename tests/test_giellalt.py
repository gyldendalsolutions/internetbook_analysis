from concurrent.futures import ThreadPoolExecutor

from internetbook_analysis import giellalt

WORDS = {
    "kal": ["ilinniarfissuarmi", "atuarpoq", "kalaallisut", "danmarkimi", "nunatsinni", "qwxzy"],
    "fao": ["skúlanum", "føroyum", "arbeiðsuppgávur", "bókmentir", "qwxzy"],
}


def test_concurrent_lookups_match_serial_ones():
    """A lookup's state is on the shared C++ analyser; threads must not mix."""
    expected = {(code, w): giellalt.lookup(code, w) for code, ws in WORDS.items() for w in ws}
    jobs = list(expected) * 200
    with ThreadPoolExecutor(max_workers=16) as pool:
        results = list(pool.map(lambda job: giellalt.lookup(*job), jobs))
    assert all(r == expected[job] for job, r in zip(jobs, results))
    assert expected[("kal", "ilinniarfissuarmi")] and expected[("kal", "qwxzy")] == []
