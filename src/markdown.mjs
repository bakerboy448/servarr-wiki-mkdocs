const docs = new URL('../docs/', import.meta.url);

/** Turn a link to a file in docs/ into its address on the site: "../vpn.md#x" to "/vpn/#x". */
function address(base) {
  return (node, ctx) => {
    if (/^(#|\/\/|[a-z][a-z0-9+.-]*:)/i.test(node.url)) return;
    const target = node.url.startsWith('/')
      ? new URL(`.${node.url}`, docs)
      : new URL(node.url, ctx.fileURL);
    if (!target.pathname.startsWith(docs.pathname)) return;
    const path = target.pathname
      .slice(docs.pathname.length)
      .replace(/(^|\/)index\.md$/, '$1')
      .replace(/\.md$/, '/');
    ctx.setProperty(node, 'url', `${base.replace(/\/$/, '')}/${path}${target.search}${target.hash}`);
  };
}

/** What the pages need on top of Starlight: links between .md files, and Wiki.js line breaks. */
const links = (base) => ({
  name: 'wiki-markdown',
  link: address(base),
  image: address(base),
  definition: address(base),
  text(node, ctx) {
    if (!node.value.includes('\n')) return;
    ctx.replaceNode(
      node,
      node.value
        .split('\n')
        .flatMap((value, line) => [...(line ? [{ type: 'break' }] : []), { type: 'text', value }]),
    );
  },
});

/**
 * Starlight prints the title as the only level 1 heading. Many Servarr/Wiki pages use level 1 for
 * their sections too. On such a page, every heading from the first of those on moves one level down.
 * docs/ keeps the levels of Servarr/Wiki, so that a sync does not conflict.
 */
const headingLevels = () => {
  let shift = 0;
  return {
    name: 'wiki-heading-levels',
    heading(node, ctx) {
      if (node.depth === 1) shift = 1;
      if (shift) ctx.setProperty(node, 'depth', Math.min(node.depth + shift, 6));
    },
  };
};

export const wikiMarkdown = (base) => [links(base), headingLevels];
