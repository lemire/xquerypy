
for $item in //item
where $item/price > 10
order by $item/name
return $item/name