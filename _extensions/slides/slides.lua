-- Intègre une section des slides dans un chapitre, dans une <iframe> propre.
--
-- Usage : {{< slides git-rappels >}}
--         {{< slides traitement-des-donn%C3%A9es-volumineuses title="Slides sur le Big Data" >}}
--
-- Le premier argument est l'ancre de la section (la partie après `#/` dans l'URL
-- des slides ; elle doit correspondre à un titre de `slides/sections/`).
-- L'URL est relative au chapitre : les slides sont à `slides/` à la racine du
-- site du profil en cours (`_site/` en FR, `_site/en/` en EN), donc l'aperçu
-- local et les forks affichent leurs propres slides.

local function is_english()
  local profile = os.getenv('QUARTO_PROFILE') or ''
  for name in profile:gmatch('[^,%s]+') do
    if name == 'en' then return true end
  end
  return false
end

-- Nombre de dossiers entre la racine du projet et le fichier en cours de rendu.
local function depth()
  local input = quarto.doc.input_file or ''
  local root = (quarto.project and quarto.project.directory) or ''
  input = input:gsub('\\', '/')
  root = root:gsub('\\', '/')
  if root ~= '' and input:sub(1, #root) == root then
    input = input:sub(#root + 1)
  end
  input = input:gsub('^/', '')
  local _, n = input:gsub('/', '')
  return n
end

local function escape(s)
  return (s:gsub('&', '&amp;'):gsub('"', '&quot;'):gsub('<', '&lt;'):gsub('>', '&gt;'))
end

return {
  ['slides'] = function(args, kwargs, meta)
    if not quarto.doc.is_format('html') then return pandoc.Null() end
    local anchor = args[1] and pandoc.utils.stringify(args[1]) or ''
    anchor = anchor:gsub('^#?/?', '')
    local title = kwargs['title'] and pandoc.utils.stringify(kwargs['title']) or ''
    if title == '' then
      title = is_english() and 'Slides for this chapter' or 'Slides de ce chapitre'
    end
    local src = string.rep('../', depth()) .. 'slides/'
    if anchor ~= '' then src = src .. '#/' .. anchor end
    return pandoc.RawBlock('html',
      '<iframe class="slides-embed" src="' .. escape(src) ..
      '" title="' .. escape(title) .. '" loading="lazy"' ..
      ' width="100%" style="display:block;width:100%;aspect-ratio:16/9;height:auto;"' ..
      ' allowfullscreen></iframe>')
  end
}
