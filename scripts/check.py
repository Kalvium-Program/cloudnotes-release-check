import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZONES = ('zone-a', 'zone-b')


def read_config(name):
    try:
        data = json.loads((ROOT / 'config' / (name + '.json')).read_text(encoding='utf-8'))
        if isinstance(data, dict):
            return data
    except (ValueError, OSError) as error:
        print('  Could not read config/{}.json: {}'.format(name, error))
        return None
    print('  config/{}.json must contain a JSON object'.format(name))
    return None


def result(ok, text):
    print('  {} {}'.format('OK' if ok else 'FAIL:', text))
    return ok


def dns():
    data = read_config('dns')
    if data is None:
        return False
    host, kind, address = (data.get(key) for key in ('host', 'type', 'address'))
    return all([
        result(host == 'notes.example' and kind == 'A', 'record: {!r} {!r}'.format(host, kind)),
        result(address == '192.0.2.20', 'gateway address: {!r}'.format(address)),
    ])


def gateway():
    data = read_config('gateway')
    if data is None:
        return False
    backend, port = (data.get(key) for key in ('backend_group', 'tcp_port'))
    return all([
        result(backend == 'notes-api', 'backend group: {!r}'.format(backend)),
        result(type(port) is int and port == 8080, 'TCP port: {!r}'.format(port)),
    ])


def availability():
    data = read_config('deployment')
    if data is None:
        return False
    backends = data.get('backends')
    if not isinstance(backends, list) or not all(isinstance(item, dict) for item in backends):
        return result(False, 'backends must be a list of server objects')
    ids = [item.get('id') for item in backends]
    placed = all(item.get('zone') in ZONES for item in backends)
    valid_ids = all(isinstance(i, str) and i and i == i.strip() for i in ids)
    distinct = valid_ids and len(set(ids)) == len(ids)
    checks = [result(placed and distinct and len(ids) >= 2, 'at least two uniquely named backends in allowed zones')]
    for zone in ZONES:
        survivors = [item for item in backends if item.get('zone') in ZONES and item['zone'] != zone]
        checks.append(result(bool(survivors), '{} offline: {} backend(s) remain'.format(zone, len(survivors))))
    return all(checks)


def main():
    parser = argparse.ArgumentParser(description='Check the local CloudNotes model.')
    parser.add_argument('check', choices=('dns', 'gateway', 'network', 'availability', 'all'))
    selected = parser.parse_args().check
    suites = {'dns': (dns,), 'gateway': (gateway,), 'network': (dns, gateway),
              'availability': (availability,), 'all': (dns, gateway, availability)}
    passed = []
    for check in suites[selected]:
        print(check.__name__.upper())
        ok = check()
        print('{}: {}'.format(check.__name__.upper(), 'PASS' if ok else 'FAIL'))
        passed.append(ok)
    if selected in ('all', 'network'):
        print('{}: {}'.format(selected.upper(), 'PASS' if all(passed) else 'FAIL'))
    return 0 if all(passed) else 1


if __name__ == '__main__':
    raise SystemExit(main())
