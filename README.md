# rispy - an RIS file parser/writer for Python

[![PyPI Version](https://badge.fury.io/py/rispy.svg)](https://pypi.org/project/rispy/)
[![PyPI Downloads](https://img.shields.io/pypi/dm/rispy)](https://pypistats.org/packages/rispy)

A Python reader/writer of [RIS](https://en.wikipedia.org/wiki/RIS_(file_format)) reference files.

*Pronunciation* - `rispee` - like "crispy", but without the c.

## Usage

To parse an RIS file into a list of dictionaries:

```python
>>> import rispy
>>> from pathlib import Path

>>> bibliography_file = Path('tests/data/example_full.ris')
>>> entries = rispy.load(bibliography_file)

>>> for entry in entries:
...     print(entry['id'])
...     print(entry['first_authors'])
12345
['Marx, Karl', 'Lindgren, Astrid']
12345
['Marxus, Karlus', 'Lindgren, Astrid']

```

Similar to [json](https://docs.python.org/3/library/json.html) in the standard library, use `load` to load from a file object or `loads` to load from a string:

To write a list of dictionaries to a RIS file:

```python
>>> entries = [
... {'type_of_reference': 'JOUR',
...    'id': '42',
...    'primary_title': 'The title of the reference',
...    'first_authors': ['Marxus, Karlus', 'Lindgren, Astrid']
...  }, {
...    'type_of_reference': 'JOUR',
...    'id': '43',
...    'primary_title': 'Reference 43',
...    'abstract': 'Lorem ipsum'
...  }]
>>> ris_text = rispy.dumps(entries)
>>> print(ris_text)
1.
TY  - JOUR
ID  - 42
T1  - The title of the reference
A1  - Marxus, Karlus
A1  - Lindgren, Astrid
ER  -
2.
TY  - JOUR
ID  - 43
T1  - Reference 43
AB  - Lorem ipsum
ER  -

```

Use `dump` to write to a file object, or `dumps` to write to a string.

## TAG_KEY_MAPPING

Most fields contain string values, but some like first_authors (A1) are parsed into lists. The default mapping is
created from specifications scattered around the web, but to our knowledge there is not one single source of RIS truth,
so these may need to be modified for specific export systems:

- [Wikipedia](https://en.wikipedia.org/wiki/RIS_(file_format))
- [ResearcherId](https://web.archive.org/web/20170707033254/http://www.researcherid.com/resources/html/help_upload.htm)
- [Refman](https://web.archive.org/web/20110930172154/http://www.refman.com/support/risformat_intro.asp)
- [Refman (RIS format)](https://web.archive.org/web/20110930172154/http://www.refman.com/support/risformat_intro.asp)
- [Zotero](https://github.com/zotero/translators/blob/master/RIS.js)

### Complete list of ListType tags

```python
>>> print(sorted(rispy.LIST_TYPE_TAGS))
['A1', 'A2', 'A3', 'A4', 'AU', 'KW', 'N1', 'UR']

```

### Complete default mapping

```python
>>> from pprint import pprint
>>> pprint(rispy.TAG_KEY_MAPPING)
{'A1': 'first_authors',
 'A2': 'secondary_authors',
 'A3': 'tertiary_authors',
 'A4': 'subsidiary_authors',
 'AB': 'abstract',
 'AD': 'author_address',
 'AN': 'accession_number',
 'AU': 'authors',
 'C1': 'custom1',
 'C2': 'custom2',
 'C3': 'custom3',
 'C4': 'custom4',
 'C5': 'custom5',
 'C6': 'custom6',
 'C7': 'custom7',
 'C8': 'custom8',
 'CA': 'caption',
 'CN': 'call_number',
 'CY': 'place_published',
 'DA': 'date',
 'DB': 'name_of_database',
 'DO': 'doi',
 'DP': 'database_provider',
 'EP': 'end_page',
 'ER': 'end_of_reference',
 'ET': 'edition',
 'ID': 'id',
 'IS': 'number',
 'J2': 'alternate_title1',
 'JA': 'alternate_title2',
 'JF': 'alternate_title3',
 'JO': 'journal_name',
 'KW': 'keywords',
 'L1': 'file_attachments1',
 'L2': 'file_attachments2',
 'L4': 'figure',
 'LA': 'language',
 'LB': 'label',
 'M1': 'note',
 'M3': 'type_of_work',
 'N1': 'notes',
 'N2': 'notes_abstract',
 'NV': 'number_of_volumes',
 'OP': 'original_publication',
 'PB': 'publisher',
 'PY': 'year',
 'RI': 'reviewed_item',
 'RN': 'research_notes',
 'RP': 'reprint_edition',
 'SE': 'section',
 'SN': 'issn',
 'SP': 'start_page',
 'ST': 'short_title',
 'T1': 'primary_title',
 'T2': 'secondary_title',
 'T3': 'tertiary_title',
 'TA': 'translated_author',
 'TI': 'title',
 'TT': 'translated_title',
 'TY': 'type_of_reference',
 'UK': 'unknown_tag',
 'UR': 'urls',
 'VL': 'volume',
 'Y1': 'publication_year',
 'Y2': 'access_date'}

```

### Override key mapping

The parser uses a `TAG_KEY_MAPPING`, which one can override by calling `rispy.load()` with the `mapping` parameter.

```python
>>> from copy import deepcopy

>>> bibliography_file = Path('tests/data/example_full.ris')
>>> mapping = deepcopy(rispy.TAG_KEY_MAPPING)
>>> mapping.update(SP="pages_RENAMED")
>>> entries = rispy.load(bibliography_file, mapping=mapping)

>>> pprint(sorted(entries[0].keys()))
['alternate_title2',
 'alternate_title3',
 'file_attachments2',
 'first_authors',
 'id',
 'issn',
 'keywords',
 'note',
 'notes_abstract',
 'number',
 'pages_RENAMED',
 'place_published',
 'primary_title',
 'publication_year',
 'publisher',
 'secondary_authors',
 'type_of_reference',
 'urls',
 'volume']

```

List tags can be customized in the same way, by passing a list to the `list_tags` parameter.

## Custom implementations

Not all RIS files follow the same formatting guidelines. There is an interface for creating custom implementations for
reading and writing such files. An implementation contains the methods and parameters used to work with RIS files, and
should be passed to `rispy.load()` or `rispy.dump()`.

Creating a custom implementation involves creating a class that inherits a base class, and overriding the necessary
variables and methods.

### A Custom Parser

Custom parsers can inherit `RisParser` (the default parser). Various parameters and methods can be overridden when creating a new parser.

To read lines in a different format, override `parse_line`. It returns the tag and the content of a line, or `None`
instead of the tag if the line continues the previous one.

For example, this parser reads files with an equals sign between the tag and the content, and ignores notes:

```python
>>> class EqualsParser(rispy.RisParser):
...     """Read files with lines such as `TI=Title`."""
...
...     DEFAULT_IGNORE = ["N1"]
...
...     def parse_line(self, line: str) -> tuple[str | None, str]:
...         if line[2:3] == "=":
...             return line[:2], line[3:].strip()
...         return None, line.strip()

>>> text = """\
... TY=JOUR
... AU=Watson
... AU=Crick
... N1=A note
... TI=Molecular Structure of Nucleic Acids
... ER=
... """

>>> pprint(rispy.loads(text, implementation=EqualsParser))
[{'authors': ['Watson', 'Crick'],
  'title': 'Molecular Structure of Nucleic Acids',
  'type_of_reference': 'JOUR'}]

```

### A Custom Writer

Writing is very similar to parsing. A custom writer class can inherit `BaseWriter` or one if its subclasses, such as
`RisWriter`.

As an example, to add a numeric header for each reference:

```python
>>> class CustomWriter(rispy.RisWriter):
...    START_TAG = "TY"
...    PATTERN = "{tag}  - {value}"
...    DEFAULT_MAPPING = rispy.TAG_KEY_MAPPING
...    DEFAULT_LIST_TAGS = rispy.LIST_TYPE_TAGS
...
...    def set_header(self, count: int) -> str:
...        return f"CUSTOM #{count}."

>>> refs = [{
...   'type_of_reference': 'JOUR',
...   'authors': ['Watson', 'Crick'],
...   'title': 'Molecular Structure of Nucleic Acids'
... }]

>>> print(rispy.dumps(refs, implementation=CustomWriter))
CUSTOM #1.
TY  - JOUR
AU  - Watson
AU  - Crick
TI  - Molecular Structure of Nucleic Acids
ER  -

```

## Other functionality

Other various utilities included in `rispy` are documented below.

### Reference type conversion

A method is available to convert common RIS reference types into more readable terms. It takes a list of references and
returns a copy of that list with modified reference types. The map for this conversion is located in `config.py`.

```python
>>> from rispy.utils import convert_reference_types

>>> refs = [{"type_of_reference": "JOUR"}]
>>> print(convert_reference_types(refs))
[{'type_of_reference': 'Journal'}]

```

## Software for other RIS-like formats

Some RIS-like formats contain rich citation data, for example lists and nested attributes, that `rispy` does not
support. Software specializing in these formats includes:

* [nbib](https://pypi.org/project/nbib/) - parses the "PubMed" or "MEDLINE" format

## Developer instructions

Requires:

* [uv](https://docs.astral.sh/uv/)
* [just](https://github.com/casey/just)

Then, run these commands:

```bash
# setup environment
just install

# list available tasks
just

# check formatting, linting, and types
just check

# reformat code
just format

# run tests
just test

# run benchmark tests
just bench
```
