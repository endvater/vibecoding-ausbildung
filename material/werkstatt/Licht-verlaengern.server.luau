-- In Roblox Studio als Script in ServerScriptService einsetzen.
local dauer = 5
local feld = Instance.new("Part")
feld.Name = "MeineSzene"
feld.Anchored = true
feld.Size = Vector3.new(10, 1, 10)
feld.Position = Vector3.new(0, 3, -10)
feld.Color = Color3.fromRGB(52, 70, 95)
feld.Parent = workspace

local prompt = Instance.new("ProximityPrompt")
prompt.ActionText = "Licht an"
prompt.ObjectText = "Deine Szene"
prompt.HoldDuration = 0
prompt.Parent = feld

local letzterImpuls = 0
prompt.Triggered:Connect(function()
    letzterImpuls += 1
    local meinImpuls = letzterImpuls
    feld.Material = Enum.Material.Neon
    feld.Color = Color3.fromRGB(103, 255, 202)
    task.wait(dauer)
    if meinImpuls ~= letzterImpuls then return end
    feld.Material = Enum.Material.Plastic
    feld.Color = Color3.fromRGB(52, 70, 95)
end)
