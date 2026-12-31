-- ::: {.definition title="..."} ... :::  becomes the matching UniPD box
local boxes = { definition = true, theorem = true, lemma = true, example = true, note = true, warning = true }

function Div(div)
  if FORMAT ~= "typst" then return nil end
  for _, class in ipairs(div.classes) do
    if boxes[class] then
      local title = div.attributes.title
      local open = "#" .. class
      if title then open = open .. "(title: \"" .. title:gsub('[\\"]', "\\%0") .. "\")" end
      local out = pandoc.List({ pandoc.RawBlock("typst", open .. "[") })
      out:extend(div.content)
      out:insert(pandoc.RawBlock("typst", "]"))
      return out
    end
  end
end
