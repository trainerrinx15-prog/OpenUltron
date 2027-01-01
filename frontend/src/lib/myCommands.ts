/** My zero-latency phone commands: "open <name>" goes to a website with no AI call. */
const SITES: Record<string, string> = {
  github: 'https://github.com',
  instagram: 'https://www.instagram.com',
  'youtube studio': 'https://studio.youtube.com',
};

export function myCommand(text: string): { action: string; text: string } | null {
  const name = text.match(/^(?:open|launch|start) (?:my )?(.+?)$/i)?.[1].toLowerCase();
  return name && Object.prototype.hasOwnProperty.call(SITES, name) ? { action: 'url', text: SITES[name] } : null;
}
