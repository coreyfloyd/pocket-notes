import argparse, json, pathlib

STORE = pathlib.Path.home() / '.pocket-notes.json'


def load():
    return json.loads(STORE.read_text()) if STORE.exists() and STORE.read_text().strip() else []


def save(notes):
    STORE.write_text(json.dumps(notes, indent=2))


def search(notes, query):
    query = query.lower()
    return [n for n in notes if query in n['text'].lower() or query in (t.lower() for t in n['tags'])]


def main():
    parser = argparse.ArgumentParser(prog='pocket-notes')
    sub = parser.add_subparsers(dest='command', required=True)
    add = sub.add_parser('add'); add.add_argument('text'); add.add_argument('--tag', action='append', default=[])
    ls = sub.add_parser('list'); ls.add_argument('--tag')
    find = sub.add_parser('search'); find.add_argument('query')
    args = parser.parse_args()
    notes = load()
    if args.command == 'add':
        notes.append({'text': args.text, 'tags': args.tag}); save(notes)
    elif args.command == 'list':
        for n in notes:
            if not args.tag or args.tag in n['tags']: print(n['text'])
    else:
        for n in search(notes, args.query): print(n['text'])


if __name__ == '__main__':
    main()
