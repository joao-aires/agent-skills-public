/* Path globs shared by the assertions and the conversation driver: `dir/**`,
 * `dir/`, `*` within a segment, `**` across segments, or an exact path. */
export function globMatch(file, glob) {
  if (glob.endsWith('/**')) return file.startsWith(glob.slice(0, -2));
  if (glob.endsWith('/')) return file.startsWith(glob);
  if (glob.includes('*')) {
    const pattern = glob
      .split('**')
      .map((part) => part.split('*').map((piece) => piece.replace(/[.+?^${}()|[\]\\]/g, '\\$&')).join('[^/]*'))
      .join('.*');
    return new RegExp(`^${pattern}$`).test(file);
  }
  return file === glob;
}
