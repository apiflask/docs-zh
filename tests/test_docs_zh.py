from pathlib import Path

import pytest


@pytest.fixture(scope='module')
def render():
    markdown = pytest.importorskip('markdown')
    mkdocs = pytest.importorskip('mkdocs.config')
    pytest.importorskip('pymdownx')
    path = Path(__file__).resolve().parents[1] / 'mkdocs.yml'
    config = mkdocs.load_config(config_file=str(path), plugins=[], theme='mkdocs')
    config = config.plugins.on_config(config)
    return markdown.Markdown(
        extensions=config.markdown_extensions, extension_configs=config.mdx_configs
    ).convert


def test_chinese_soft_wraps(render):
    assert render('中文\n换行') == '<p>中文换行</p>'
    assert render('详情，\n请看**示\n例**。') == '<p>详情，请看<strong>示例</strong>。</p>'


def test_preserve_breaks_and_spaces(render):
    assert render('中文  \n换行') == '<p>中文<br />\n换行</p>'
    assert render('中文\n\n换行') == '<p>中文</p>\n<p>换行</p>'
    assert render('two\nwords') == '<p>two\nwords</p>'
    assert render('中 文') == '<p>中 文</p>'


def test_preserve_code(render):
    assert '中文\n换行' in render('```\n中文\n换行\n```')
    assert '中文\n换行' in render('`中文\n换行`')
