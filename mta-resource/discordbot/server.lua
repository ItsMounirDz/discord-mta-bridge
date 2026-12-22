function getFromXML(_)
if _ == "rules" then 
	File = xmlLoadFile("rules.xml") 
	if not File then 
	xml = xmlCreateFile("rules.xml", "rules")
	-- Create the first rule node
	local rule1 = xmlCreateChild(xml, "rule")
	xmlNodeSetValue(rule1, "Rule 1")

	-- Create the second rule node
	local rule2 = xmlCreateChild(xml, "rule")
	xmlNodeSetValue(rule2, "Rule 2")
	xmlSaveFile(xml)
	xmlUnloadFile(xml)
	File = xmlLoadFile("rules.xml")
	end 
elseif _ == "info" then
	File = xmlLoadFile("info.xml") 
	if not File then 
	xml = xmlCreateFile("info.xml", "infos")
	-- Create the first rule node
	local info1 = xmlCreateChild(xml, "info")
	xmlNodeSetValue(info1, "Info 1")

	-- Create the second rule node
	local info2 = xmlCreateChild(xml, "info")
	xmlNodeSetValue(info2, "Info 2")
	xmlSaveFile(xml)
	xmlUnloadFile(xml)
	File = xmlLoadFile("info.xml")
	end 
elseif _ == "admin" then
	File = xmlLoadFile("adminrules.xml") 
	if not File then 
	xml = xmlCreateFile("adminrules.xml", "rules")
	-- Create the first rule node
	local rule1 = xmlCreateChild(xml, "rule")
	xmlNodeSetValue(rule1, "Rule 1")

	-- Create the second rule node
	local rule2 = xmlCreateChild(xml, "rule")
	xmlNodeSetValue(rule2, "Rule 2")
	xmlSaveFile(xml)
	xmlUnloadFile(xml)
	File = xmlLoadFile("adminrules.xml")
	end 
	end 
	local gets = xmlNodeGetChildren(File)
	local tabla = {}
	for i,v in pairs(gets) do 
	table.insert(tabla,xmlNodeGetValue(v))
	end 
	xmlUnloadFile(File)
	return tabla
end 

function UpdateXML(name,oldValue,newValue)
stat = "Failed"
if oldValue ~= "" and newValue ~= "" then 
	if name == "info" then 
		File = xmlLoadFile("info.xml") 
		gett = xmlNodeGetChildren(File)
		for i,v in pairs(gett) do 
			if xmlNodeGetValue(v) == oldValue then 
			xmlNodeSetValue(v,newValue)
			stat = "Done"
			end 
		end 
		xmlSaveFile(File)
		xmlUnloadFile(File)
	elseif name == "rules" then 
		File = xmlLoadFile("rules.xml") 
		gett = xmlNodeGetChildren(File)
		for i,v in pairs(gett) do 
			if xmlNodeGetValue(v) == oldValue then 
			xmlNodeSetValue(v,newValue)
			stat = "Done"
			end 
		end 
		xmlSaveFile(File)
		xmlUnloadFile(File)
	elseif name =="admin" then 
		File = xmlLoadFile("adminrules.xml") 
		gett = xmlNodeGetChildren(File)
		for i,v in pairs(gett) do 
			if xmlNodeGetValue(v) == oldValue then 
			xmlNodeSetValue(v,newValue)
			stat = "Done"
			end 
		end 
		xmlSaveFile(File)
		xmlUnloadFile(File)
	end 
elseif oldValue ~= "" and newValue == "" then 
	if name == "info" then 
		File = xmlLoadFile("info.xml") 
		gett = xmlNodeGetChildren(File)
		for i,v in pairs(gett) do 
			if xmlNodeGetValue(v) == oldValue then 
			xmlDestroyNode(v)
			stat = "Done"
			end 
		end 
		xmlSaveFile(File)
		xmlUnloadFile(File)
	elseif name == "rules" then 
		File = xmlLoadFile("rules.xml") 
		gett = xmlNodeGetChildren(File)
		for i,v in pairs(gett) do 
			if xmlNodeGetValue(v) == oldValue then 
			xmlDestroyNode(v)
			stat = "Done"
			end 
		end 
		xmlSaveFile(File)
		xmlUnloadFile(File)
	elseif name =="admin" then 
		File = xmlLoadFile("adminrules.xml") 
		gett = xmlNodeGetChildren(File)
		for i,v in pairs(gett) do 
			if xmlNodeGetValue(v) == oldValue then 
			xmlDestroyNode(v)
			stat = "Done"
			end 
		end 
		xmlSaveFile(File)
		xmlUnloadFile(File)
	end
elseif oldValue == "" and newValue ~= "" then
	if name == "info" then 
		File = xmlLoadFile("info.xml") 
		ch = xmlCreateChild(File,"info")
		xmlNodeSetValue(ch,newValue)
		stat = "Done"
		xmlSaveFile(File)
		xmlUnloadFile(File)
	elseif name == "rules" then 
		File = xmlLoadFile("rules.xml") 
		ch = xmlCreateChild(File,"rule")
		xmlNodeSetValue(ch,newValue)
		stat = "Done"
		xmlSaveFile(File)
		xmlUnloadFile(File)
	elseif name =="admin" then 
		File = xmlLoadFile("adminrules.xml") 
		ch = xmlCreateChild(File,"rule")
		xmlNodeSetValue(ch,newValue)
		stat = "Done"
		xmlSaveFile(File)
		xmlUnloadFile(File)
	end
end 
return stat end

function giveUserRank(username,rank)
if not username then return "username" end
if not rank then return "rank" end
if not getAccount(username) then return "No Account" end 
if not aclGetGroup(rank) then return "No Rank" end 
if isObjectInACLGroup("user."..username,aclGetGroup(rank)) then return "Already" end 
aclGroupAddObject(aclGetGroup(rank),"user."..username)
return true 
end 

function removeUserRank(username,rank)
if not username then return "username" end
if not rank then return "rank" end
if not getAccount(username) then return "No Account" end 
if not aclGetGroup(rank) then return "No Rank" end 
if not isObjectInACLGroup("user."..username,aclGetGroup(rank)) then return "None" end 
aclGroupRemoveObject(aclGetGroup(rank),"user."..username)
return true 
end 

function getPlayersNumber()
return {getPlayerCount(),getMaxPlayers()}
end 

