from spaday_evangelion import example, gallery, package


def test_gallery_renders_published_components():
    tags = {cls.tag for cls in package.components}
    sections = gallery.page.to_node()["slots"]["default"][2:]
    assert {child["tag"] for section in sections for child in section["slots"]["default"] if child["tag"].startswith("eva-")} == tags
    assert len(sections) == len(tags)
    assert set(gallery.samples) == {tag.removeprefix("eva-") for tag in tags}


def test_standard_example():
    assert example.initial_store == {"reserve": False}
    assert {child["tag"] for child in example.page.to_node()["slots"]["default"]} >= {"eva-switch", "eva-progress"}
