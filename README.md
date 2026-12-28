# Simple Text Stats

A tiny, dependency-free Python command-line tool that counts lines, words, characters, and sentences.

## Use

From a file:

```sh
python3 textstats.py README.md
```

From standard input:

```sh
echo "Hello world!" | python3 textstats.py
```

## Test

```sh
python3 -m unittest -v
```

## License

MIT
