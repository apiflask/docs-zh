"""Keep Chinese text together when Markdown source lines wrap."""

import re

from markdown.extensions import Extension
from markdown.treeprocessors import Treeprocessor

_CHINESE = r'[\u3400-\u9fff\uf900-\ufaff，。！？、；：“”‘’（）《》【】]'
_SOFT_WRAP = re.compile(rf'(?<={_CHINESE})\n(?={_CHINESE})')


class ChineseSoftWraps(Treeprocessor):
    def run(self, root):
        if root.tag in ('code', 'pre'):
            return
        if root.text:
            root.text = _SOFT_WRAP.sub('', root.text)
        for child in root:
            self.run(child)
            if child.tail:
                child.tail = _SOFT_WRAP.sub('', child.tail)


class ChineseTypography(Extension):
    def extendMarkdown(self, md):
        # Inline markup and explicit breaks have already been parsed.
        md.treeprocessors.register(ChineseSoftWraps(md), 'chinese-soft-wraps', 15)


def on_config(config):
    config.markdown_extensions.append(ChineseTypography())
