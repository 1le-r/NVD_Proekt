export function useCategory() {
  const emoji = (cat = '') => {
    const l = cat.toLowerCase()
    if (l.includes('sport'))                        return '🏆'
    if (l.includes('concert') || l.includes('music')) return '🎵'
    if (l.includes('festival'))                     return '🎪'
    if (l.includes('theater') || l.includes('theatre')) return '🎭'
    if (l.includes('opera')   || l.includes('ballet'))  return '🩰'
    if (l.includes('comedy'))                       return '😂'
    return '🎟️'
  }

  const color = (cat = '') => {
    const l = cat.toLowerCase()
    if (l.includes('sport'))                           return { bg: 'rgba(251,191,36,.12)',  text: '#fbbf24', border: 'rgba(251,191,36,.25)'  }
    if (l.includes('concert') || l.includes('music'))  return { bg: 'rgba(139,120,250,.14)', text: '#8b78fa', border: 'rgba(139,120,250,.28)'  }
    if (l.includes('festival'))                        return { bg: 'rgba(244,114,182,.12)', text: '#f472b6', border: 'rgba(244,114,182,.25)'  }
    if (l.includes('theater') || l.includes('theatre'))return { bg: 'rgba(52,211,153,.10)',  text: '#34d399', border: 'rgba(52,211,153,.22)'   }
    if (l.includes('opera')   || l.includes('ballet')) return { bg: 'rgba(96,165,250,.12)',  text: '#60a5fa', border: 'rgba(96,165,250,.25)'   }
    if (l.includes('comedy'))                          return { bg: 'rgba(45,212,191,.10)',   text: '#2dd4bf', border: 'rgba(45,212,191,.22)'   }
    return { bg: 'rgba(255,255,255,.07)', text: '#aaabcc', border: 'rgba(255,255,255,.12)' }
  }

  const cssVars = (cat) => {
    const c = color(cat)
    return { '--cb': c.bg, '--ct': c.text, '--cbr': c.border }
  }

  return { emoji, color, cssVars }
}
