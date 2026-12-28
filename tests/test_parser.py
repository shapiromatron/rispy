from io import StringIO
from pathlib import Path

import pytest

import rispy
from rispy.utils import convert_reference_types

DATA_DIR = Path(__file__).parent.resolve() / "data"


@pytest.fixture
def example_basic():
    # expected output from `example_basic.ris`
    return [
        {
            "type_of_reference": "JOUR",
            "authors": ["Shannon,Claude E."],
            "year": "1948/07//",
            "title": "A Mathematical Theory of Communication",
            "alternate_title3": "Bell System Technical Journal",
            "start_page": "379",
            "end_page": "423",
            "volume": "27",
        }
    ]


def test_load_file(example_basic):
    # test with file object
    filepath = DATA_DIR / "example_basic.ris"
    with open(filepath) as f:
        entries = rispy.load(f)
    assert example_basic == entries


def test_load_file_noreadline(example_basic):
    # test with file object that has no readline

    class NoReadline(StringIO):
        @property
        def readline(self):
            raise AttributeError("Not found")

    filepath = DATA_DIR / "example_basic.ris"
    f = NoReadline(filepath.read_text())
    assert not hasattr(f, "readline")
    entries = rispy.load(f)
    assert example_basic == entries


def test_load_path(example_basic):
    # test with Path object
    filepath = DATA_DIR / "example_basic.ris"
    p = Path(filepath)
    entries = rispy.load(p)
    assert example_basic == entries


def test_load_bad_file():
    with pytest.raises(ValueError, match="File must be a file-like object or a Path object"):
        rispy.load("test")  # type: ignore


def test_loads(example_basic):
    ristext = (DATA_DIR / "example_basic.ris").read_text()
    assert example_basic == rispy.loads(ristext)


def test_load_multiline_ris():
    filepath = DATA_DIR / "example_multiline.ris"
    expected = {
        "type_of_reference": "JOUR",
        "notes_abstract": "first line, ER then second line and at the end the last line",
        "notes": ["first line", "* second line", "* last line"],
    }
    with open(filepath) as f:
        entries = rispy.load(f)

    for entry in entries:
        assert expected == entry


def test_load_example_full_ris():
    filepath = DATA_DIR / "example_full.ris"
    expected = [
        {
            "type_of_reference": "JOUR",
            "id": "12345",
            "primary_title": "Title of reference",
            "first_authors": ["Marx, Karl", "Lindgren, Astrid"],
            "secondary_authors": ["Glattauer, Daniel"],
            "publication_year": "2014//",
            "notes_abstract": "BACKGROUND: Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Aenean commodo ligula eget dolor. Aenean massa. Cum sociis natoque penatibus et magnis dis parturient montes, nascetur ridiculus mus.  RESULTS: Donec quam felis, ultricies nec, pellentesque eu, pretium quis, sem. Nulla consequat massa quis enim. CONCLUSIONS: Donec pede justo, fringilla vel, aliquet nec, vulputate eget, arcu. In enim justo, rhoncus ut, imperdiet a, venenatis vitae, justo. Nullam dictum felis eu pede mollis pretium.",  # noqa: E501
            "keywords": ["Pippi", "Nordwind", "Piraten"],
            "alternate_title3": "Lorem",
            "alternate_title2": "lorem",
            "volume": "9",
            "number": "3",
            "start_page": "e0815",
            "place_published": "United States",
            "publisher": "Fun Factory",
            "issn": "1932-6208",
            "note": "1008150341",
            "file_attachments2": "http://example.com",
            "urls": ["http://example_url.com"],
        },
        {
            "type_of_reference": "JOUR",
            "id": "12345",
            "primary_title": "The title of the reference",
            "first_authors": ["Marxus, Karlus", "Lindgren, Astrid"],
            "secondary_authors": ["Glattauer, Daniel"],
            "publication_year": "2006//",
            "notes_abstract": "BACKGROUND: Lorem dammed ipsum dolor sit amet, consectetuer adipiscing elit. Aenean commodo ligula eget dolor. Aenean massa. Cum sociis natoque penatibus et magnis dis parturient montes, nascetur ridiculus mus.  RESULTS: Donec quam felis, ultricies nec, pellentesque eu, pretium quis, sem. Nulla consequat massa quis enim. CONCLUSIONS: Donec pede justo, fringilla vel, aliquet nec, vulputate eget, arcu. In enim justo, rhoncus ut, imperdiet a, venenatis vitae, justo. Nullam dictum felis eu pede mollis pretium.",  # noqa: E501
            "keywords": ["Pippi Langstrumpf", "Nordwind", "Piraten"],
            "alternate_title3": "Lorem",
            "alternate_title2": "lorem",
            "volume": "6",
            "number": "3",
            "start_page": "e0815341",
            "place_published": "Germany",
            "publisher": "Dark Factory",
            "issn": "1732-4208",
            "note": "1228150341",
            "file_attachments2": "http://example2.com",
            "urls": ["http://example_url.com"],
        },
    ]

    with open(filepath) as f:
        entries = rispy.load(f)
    assert expected == entries


def test_load_example_extraneous_data_ris():
    filepath = DATA_DIR / "example_extraneous_data.ris"
    expected = [
        {
            "type_of_reference": "JOUR",
            "id": "12345",
            "primary_title": "Title of reference",
            "first_authors": ["Marx, Karl", "Lindgren, Astrid"],
            "secondary_authors": ["Glattauer, Daniel"],
            "publication_year": "2014//",
            "notes_abstract": "BACKGROUND: Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Aenean commodo ligula eget dolor. Aenean massa. Cum sociis natoque penatibus et magnis dis parturient montes, nascetur ridiculus mus.  RESULTS: Donec quam felis, ultricies nec, pellentesque eu, pretium quis, sem. Nulla consequat massa quis enim. CONCLUSIONS: Donec pede justo, fringilla vel, aliquet nec, vulputate eget, arcu. In enim justo, rhoncus ut, imperdiet a, venenatis vitae, justo. Nullam dictum felis eu pede mollis pretium.",  # noqa: E501
            "keywords": ["Pippi", "Nordwind", "Piraten"],
            "alternate_title3": "Lorem",
            "alternate_title2": "lorem",
            "volume": "9",
            "number": "3",
            "start_page": "e0815",
            "place_published": "United States",
            "publisher": "Fun Factory",
            "issn": "1932-6208",
            "note": "1008150341",
            "file_attachments2": "http://example.com",
            "urls": ["http://example_url.com"],
        },
        {
            "type_of_reference": "JOUR",
            "id": "12345",
            "primary_title": "The title of the reference",
            "first_authors": ["Marxus, Karlus", "Lindgren, Astrid"],
            "secondary_authors": ["Glattauer, Daniel"],
            "publication_year": "2006//",
            "notes_abstract": "BACKGROUND: Lorem dammed ipsum dolor sit amet, consectetuer adipiscing elit. Aenean commodo ligula eget dolor. Aenean massa. Cum sociis natoque penatibus et magnis dis parturient montes, nascetur ridiculus mus.  RESULTS: Donec quam felis, ultricies nec, pellentesque eu, pretium quis, sem. Nulla consequat massa quis enim. CONCLUSIONS: Donec pede justo, fringilla vel, aliquet nec, vulputate eget, arcu. In enim justo, rhoncus ut, imperdiet a, venenatis vitae, justo. Nullam dictum felis eu pede mollis pretium.",  # noqa: E501
            "keywords": ["Pippi Langstrumpf", "Nordwind", "Piraten"],
            "alternate_title3": "Lorem",
            "alternate_title2": "lorem",
            "volume": "6",
            "number": "3",
            "start_page": "e0815341",
            "place_published": "Germany",
            "publisher": "Dark Factory",
            "issn": "1732-4208",
            "note": "1228150341",
            "file_attachments2": "http://example2.com",
            "urls": ["http://example_url.com"],
        },
    ]

    with open(filepath) as f:
        entries = rispy.load(f)
    assert expected == entries


def test_load_example_full_ris_without_whitespace():
    # Parse files without whitespace after ER tag.
    filepath = DATA_DIR / "example_full_without_whitespace.ris"
    expected = [
        {
            "type_of_reference": "JOUR",
            "id": "12345",
            "primary_title": "Title of reference",
            "first_authors": ["Marx, Karl", "Lindgren, Astrid"],
            "secondary_authors": ["Glattauer, Daniel"],
            "publication_year": "2014//",
            "notes_abstract": "BACKGROUND: Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Aenean commodo ligula eget dolor. Aenean massa. Cum sociis natoque penatibus et magnis dis parturient montes, nascetur ridiculus mus.  RESULTS: Donec quam felis, ultricies nec, pellentesque eu, pretium quis, sem. Nulla consequat massa quis enim. CONCLUSIONS: Donec pede justo, fringilla vel, aliquet nec, vulputate eget, arcu. In enim justo, rhoncus ut, imperdiet a, venenatis vitae, justo. Nullam dictum felis eu pede mollis pretium.",  # noqa: E501
            "keywords": ["Pippi", "Nordwind", "Piraten"],
            "alternate_title3": "Lorem",
            "alternate_title2": "lorem",
            "volume": "9",
            "number": "3",
            "start_page": "e0815",
            "place_published": "United States",
            "publisher": "Fun Factory",
            "issn": "1932-6208",
            "note": "1008150341",
            "file_attachments2": "http://example.com",
            "urls": ["http://example_url.com"],
        },
        {
            "type_of_reference": "JOUR",
            "id": "12345",
            "primary_title": "The title of the reference",
            "first_authors": ["Marxus, Karlus", "Lindgren, Astrid"],
            "secondary_authors": ["Glattauer, Daniel"],
            "publication_year": "2006//",
            "notes_abstract": "BACKGROUND: Lorem dammed ipsum dolor sit amet, consectetuer adipiscing elit. Aenean commodo ligula eget dolor. Aenean massa. Cum sociis natoque penatibus et magnis dis parturient montes, nascetur ridiculus mus.  RESULTS: Donec quam felis, ultricies nec, pellentesque eu, pretium quis, sem. Nulla consequat massa quis enim. CONCLUSIONS: Donec pede justo, fringilla vel, aliquet nec, vulputate eget, arcu. In enim justo, rhoncus ut, imperdiet a, venenatis vitae, justo. Nullam dictum felis eu pede mollis pretium.",  # noqa: E501
            "keywords": ["Pippi Langstrumpf", "Nordwind", "Piraten"],
            "alternate_title3": "Lorem",
            "alternate_title2": "lorem",
            "volume": "6",
            "number": "3",
            "start_page": "e0815341",
            "place_published": "Germany",
            "publisher": "Dark Factory",
            "issn": "1732-4208",
            "note": "1228150341",
            "file_attachments2": "http://example2.com",
            "urls": ["http://example_url.com"],
        },
    ]

    with open(filepath) as f:
        entries = rispy.load(f)
    assert expected == entries


def test_load_single_unknown_tag_ris():
    filepath = DATA_DIR / "example_single_unknown_tag.ris"
    expected = {
        "type_of_reference": "JOUR",
        "authors": ["Shannon,Claude E."],
        "year": "1948/07//",
        "title": "A Mathematical Theory of Communication",
        "alternate_title3": "Bell System Technical Journal",
        "start_page": "379",
        "end_page": "423",
        "volume": "27",
        "unknown_tag": {"JP": ["CRISPR", "Direct Current"]},
    }

    with open(filepath) as f:
        entries = rispy.load(f)

    assert expected == entries[0]


def test_load_multiple_unknown_tags_ris():
    filepath = DATA_DIR / "example_multi_unknown_tags.ris"
    expected = {
        "type_of_reference": "JOUR",
        "authors": ["Shannon,Claude E."],
        "year": "1948/07//",
        "title": "A Mathematical Theory of Communication",
        "alternate_title3": "Bell System Technical Journal",
        "end_page": "423",
        "volume": "27",
        "unknown_tag": {"JP": ["CRISPR"], "DC": ["Direct Current"]},
    }
    with open(filepath) as f:
        entries = rispy.load(f)
    assert expected == entries[0]


def test_starting_newline():
    fn = DATA_DIR / "example_starting_newlines.ris"
    with open(fn) as f:
        entries = rispy.load(f)
    assert len(entries) == 1


def test_strip_bom():
    expected = {
        "type_of_reference": "JOUR",
        "doi": "10.1186/s40981-020-0316-0",
    }

    filepath = DATA_DIR / "example_bom.ris"

    # we properly decode the content of this file as UTF-8, but leave the BOM
    with open(filepath, encoding="utf-8-sig") as f:
        entries = rispy.load(f)

    assert expected == entries[0]


def test_wos_ris():
    fn = DATA_DIR / "example_wos.ris"
    with open(fn) as f:
        entries = rispy.load(f, implementation=rispy.WokParser)

    assert len(entries) == 2

    title = "Interactions stabilizing the structure of the core light-harvesting complex (LHl) of photosynthetic bacteria and its subunit (B820)"  # noqa: E501
    assert entries[0]["document_title"] == title

    title = "Proximal and distal influences on ligand binding kinetics in microperoxidase and heme model compounds"  # noqa: E501
    assert entries[1]["document_title"] == title


def test_unkown_skip():
    filepath = DATA_DIR / "example_multi_unknown_tags.ris"
    expected = {
        "type_of_reference": "JOUR",
        "authors": ["Shannon,Claude E."],
        "year": "1948/07//",
        "title": "A Mathematical Theory of Communication",
        "alternate_title3": "Bell System Technical Journal",
        "end_page": "423",
        "volume": "27",
    }

    with open(filepath) as f:
        entries = rispy.load(f, skip_unknown_tags=True)
    assert expected == entries[0]


def test_type_conversion():
    refs = [
        {"type_of_reference": "JOUR", "id": "12345", "primary_title": "Title of reference"},
        {
            "type_of_reference": "BOOK",
            "id": "12345",
            "primary_title": "The title of the reference",
        },
        {"type_of_reference": "Journal", "id": "12345", "primary_title": "Title of reference"},
        {"type_of_reference": "TEST", "id": "12345", "primary_title": "Title of reference"},
    ]

    # test conversion
    test1 = convert_reference_types(refs)
    test1_types = [i["type_of_reference"] for i in test1]
    assert test1_types == [
        "Journal",
        "Whole book",
        "Journal",
        "TEST",
    ]

    # test reverse
    test2 = convert_reference_types(test1, reverse=True)
    assert test2[0:2] == refs[0:2]
    assert test2[3] == refs[3]
    assert test2[2]["type_of_reference"] == "JOUR"

    # test strict
    with pytest.raises(KeyError):
        convert_reference_types(refs, strict=True)
    refs_clean = refs[0:3]
    test3 = convert_reference_types(refs_clean, strict=True)

    # test strict in reverse
    test4 = convert_reference_types(test3, strict=True, reverse=True)
    assert test4[0:2] == refs_clean[0:2]
    assert test4[2]["type_of_reference"] == "JOUR"


def test_encodings():
    p = DATA_DIR / "example_utf_chars.ris"

    with open(p, encoding="utf-8-sig") as file:
        expected = rispy.load(file)

    with pytest.raises(UnicodeDecodeError):
        rispy.load(p, encoding="cp1252")

    entries = rispy.load(p, encoding="utf-8-sig")

    assert entries == expected


def test_list_tag_enforcement():
    filepath = DATA_DIR / "example_custom_list_tags.ris"

    expected = {
        "type_of_reference": "JOUR",
        "authors": ["Marx, Karl", "Marxus, Karlus"],
        "issn": ["12345", "ABCDEFG", "666666"],
    }

    entries = rispy.load(filepath, enforce_list_tags=False, list_tags=[])
    assert expected == entries[0]


def test_url_tag():
    filepath = DATA_DIR / "example_urls.ris"
    with open(filepath) as f:
        entries = rispy.load(f)

    assert len(entries) == 4
    assert entries[0]["urls"] == ["http://example.com"]
    assert entries[1]["urls"] == ["http://example.com", "http://www.example.com"]
    assert entries[2]["urls"] == ["http://example.com", "http://www.example.com"]
    assert entries[3]["urls"] == ["http://example.com", "http://www.example.com"]


def test_empty_tag():
    filepath = DATA_DIR / "example_empty_tag.ris"
    with open(filepath) as f:
        entries = rispy.load(f)

    assert len(entries) == 1
    assert entries[0]["number"] == "9"
    assert entries[0]["start_page"] == ""


def test_multiline_delimited_non_list_tag():
    # continuation lines of a delimited tag extend the list, even if it isn't a list tag
    text = "TY  - JOUR\nKW  - one; two\nthree; four\nER  - \n"

    entries = rispy.loads(text, list_tags=[], delimiter_tags_mapping={"KW": ";"})

    assert entries == [
        {"type_of_reference": "JOUR", "keywords": ["one", "two", "three", "four"]},
    ]


@pytest.mark.parametrize("blank", ["", "   ", "\r"])
def test_blank_lines_ignored(blank):
    # blank lines are ignored anywhere in a record
    lines = [
        *("TY  - JOUR", blank, "TI  - First", blank, "ER  - ", blank),
        *("TY  - JOUR", blank, "TI  - Second", blank, "continued", "KW  - a", blank, "KW  - b"),
        *(blank, "ZZ  - unknown", blank, "ER  - "),
    ]
    assert rispy.loads("\n".join(lines)) == [
        {"type_of_reference": "JOUR", "title": "First"},
        {
            "type_of_reference": "JOUR",
            "title": "Second continued",
            "keywords": ["a", "b"],
            "unknown_tag": {"ZZ": ["unknown"]},
        },
    ]


@pytest.mark.parametrize("last_tag", ["TI  - First", "KW  - first", "ZZ  - first"])
def test_untagged_line_after_start_tag(last_tag):
    # an untagged line before the first tag can't continue a tag from the previous record
    text = f"TY  - JOUR\n{last_tag}\nER  - \nTY  - JOUR\nuntagged\nTI  - Second\nER  - \n"
    entries = rispy.loads(text)
    assert len(entries) == 2
    assert entries[1] == {"type_of_reference": "JOUR", "title": "Second"}


def test_wok_blank_lines_ignored():
    text = "PT J\n\nAU Doe, J\n\n   Roe, R\nTI Title\n\nER\n\nEF\n"
    assert rispy.loads(text, implementation=rispy.WokParser) == [
        {"publication_type": "J", "authors": ["Doe, J", "Roe, R"], "document_title": "Title"}
    ]


def test_bom_in_text():
    # the BOM remains when decoding with utf-8 instead of utf-8-sig
    filepath = DATA_DIR / "example_bom.ris"
    text = filepath.read_text(encoding="utf-8")
    assert text.startswith("\ufeff")

    expected = rispy.load(filepath, encoding="utf-8-sig")
    assert len(expected) == 1
    assert rispy.load(filepath, encoding="utf-8") == expected
    assert rispy.loads(text) == expected


@pytest.mark.parametrize(
    "leading, expected",
    [
        ("", {}),
        ("TI  - Title\n", {"title": "Title"}),
        ("AU  - Author\n", {"authors": ["Author"]}),
    ],
)
def test_ignored_tag_continuation(leading, expected):
    text = f"TY  - JOUR\n{leading}N1  - ignored\ncontinued\nAB  - Kept\nabstract\nER  - \n"
    assert rispy.loads(text, ignore=["N1"]) == [
        {"type_of_reference": "JOUR", **expected, "abstract": "Kept abstract"}
    ]


def test_ignored_wok_tag_continuation():
    text = "PT J\nTI Title\nFN ignored\n   continued\nAB Abstract\nER\n"
    assert rispy.loads(text, implementation=rispy.WokParser) == [
        {"publication_type": "J", "document_title": "Title", "abstract": "Abstract"}
    ]


@pytest.mark.parametrize(
    "enforce_list_tags, expected",
    [
        # the second value is dropped, along with its continuation
        (True, "a"),
        (False, ["a", "b continued"]),
    ],
)
def test_repeated_tag_continuation(enforce_list_tags, expected):
    text = "TY  - JOUR\nPB  - a\nPB  - b\ncontinued\nER  - \n"
    entries = rispy.loads(text, enforce_list_tags=enforce_list_tags)
    assert entries == [{"type_of_reference": "JOUR", "publisher": expected}]


def test_unknown_tag_not_in_mapping():
    text = "PT J\nXX foo\n   bar\nER\n"
    entries = rispy.loads(text, implementation=rispy.WokParser)
    assert entries == [{"publication_type": "J", "unknown_tag": {"XX": ["foo", "bar"]}}]

    entries = rispy.loads(text, implementation=rispy.WokParser, skip_unknown_tags=True)
    assert entries == [{"publication_type": "J"}]


def test_parse_lines_list():
    lines = ["TY  - JOUR", "TI  - Title", "ER  - "]
    expected = [{"type_of_reference": "JOUR", "title": "Title"}]
    assert rispy.RisParser().parse_lines(lines) == expected
    assert rispy.RisParser().parse_lines([]) == []
