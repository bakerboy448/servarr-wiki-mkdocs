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

/**
 * '[<i class="fas fa-book"></i> Docs](x.md)' is a link that starts with an icon. The styles set the
 * space after the icon, because a space inside the link is underlined.
 */
const iconLinks = {
  name: 'wiki-icon-links',
  link(node, ctx) {
    const [icon, close, title] = node.children;
    if (icon?.type !== 'html' || !/^<i\s/.test(icon.value) || close?.value !== '</i>') return;
    if (title?.type !== 'text') return;
    ctx.setProperty(node, 'data', { hProperties: { class: 'icon-link' } });
    ctx.replaceNode(title, { type: 'text', value: title.value.replace(/^\s+/, '') });
  },
};

/**
 * Servarr/Wiki puts "&nbsp;" between the links to the platforms. Make such a paragraph a row that
 * wraps between two links, never between an icon and its name.
 */
const linkRows = {
  name: 'wiki-link-rows',
  paragraph(node, ctx) {
    const items = node.children.filter(({ type }) => type === 'link');
    const between = node.children.filter(({ type }) => type !== 'link');
    if (items.length < 2 || !between.some(({ value }) => value?.includes('\u00a0'))) return;
    if (between.some(({ type, value }) => type !== 'text' || value.trim())) return;
    ctx.setProperty(node, 'data', { hProperties: { class: 'link-row' } });
    for (const space of between) ctx.removeNode(space);
  },
};

/**
 * Wiki.js shows "- [VPN Guide *When to use one*](vpn.md)" as a link with a subtitle. Keep the
 * title as the link, and put the subtitle after it.
 */
const linkSubtitles = {
  name: 'wiki-link-subtitles',
  link(node, ctx) {
    const subtitle = node.children.at(-1);
    const before = node.children.at(-2);
    if (subtitle?.type !== 'emphasis' || before?.type !== 'text' || !/\s$/.test(before.value)) return;
    const paragraph = ctx.parent(node);
    if (paragraph.children.length > 1 || ctx.parent(paragraph)?.type !== 'listItem') return;
    const title = [...node.children.slice(0, -2), { type: 'text', value: before.value.trimEnd() }];
    ctx.replaceNode(node, [
      { type: 'link', url: node.url, title: node.title, data: node.data, children: title },
      { type: 'text', value: ' ' },
      {
        type: 'emphasis',
        data: { hName: 'span', hProperties: { class: 'link-subtitle' } },
        children: subtitle.children,
      },
    ]);
  },
};

/** Badges, logos, and icons belong in the line of text: the zoom wrapper would break the line. */
const inlineImages = {
  name: 'wiki-inline-images',
  image(node, ctx) {
    if (!/img\.shields\.io|\/logos\/|\.svg$/.test(node.url)) return;
    ctx.setProperty(node, 'data', { hProperties: { dataZoomOff: '' } });
  },
};

export const wikiMarkdown = (base) => [
  links(base),
  headingLevels,
  iconLinks,
  linkRows,
  linkSubtitles,
  inlineImages,
];
