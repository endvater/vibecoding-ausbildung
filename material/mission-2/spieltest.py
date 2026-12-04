"""Erzeugt zwei lokale Studio-Übungskopien aus Cyber TD, Stand bab321e."""
import argparse
from pathlib import Path
import xml.etree.ElementTree as ET


def source(place, name):
    item = next(i for i in place.iter("Item")
                if i.findtext("Properties/string[@name='Name']") == name)
    return item.find("Properties/ProtectedString[@name='Source']")


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Unerwarteter Projektstand bei {old!r}")
    return text.replace(old, new)


# Der Spieltest bedient dieselben Ereignisse wie die Schaltflächen im Spiel.
CLIENT = """
local rem = game.ReplicatedStorage:WaitForChild("Remotes")
local enemies = workspace:WaitForChild("Enemies")
local count = 0
local leader
enemies.ChildAdded:Connect(function(enemy)
    count += 1
    if count == 1 then leader = enemy end
    local part = enemy.PrimaryPart or enemy:FindFirstChildWhichIsA("BasePart", true)
    if not part then return end
    local tag = Instance.new("BillboardGui")
    tag.Size = UDim2.fromOffset(48, 34)
    tag.StudsOffsetWorldSpace = Vector3.new(0, 7, 0)
    tag.AlwaysOnTop = true
    tag.Adornee = part
    local label = Instance.new("TextLabel")
    label.Size = UDim2.fromScale(1, 1)
    label.Text = tostring(count)
    label.TextScaled = true
    label.BackgroundColor3 = Color3.fromRGB(20, 33, 54)
    label.TextColor3 = Color3.new(1, 1, 1)
    label.Parent = tag
    tag.Parent = part
end)
task.wait(8)
rem:WaitForChild("StartMatch"):FireServer("NeonSkyway", "Rookie")
task.wait(2)
game:GetService("RunService"):BindToRenderStep("LessonCamera", Enum.RenderPriority.Last.Value, function()
    local cam = workspace.CurrentCamera
    cam.FieldOfView = 52
    cam.CFrame = CFrame.lookAt(Vector3.new(-46, 44, 1), Vector3.new(-46, 2, -33))
end)
for _, gui in ipairs(game.Players.LocalPlayer.PlayerGui:GetChildren()) do
    if gui:IsA("ScreenGui") then gui.Enabled = false end
end
game:GetService("StarterGui"):SetCoreGuiEnabled(Enum.CoreGuiType.All, false)
task.wait(4)
rem:WaitForChild("StartWave"):FireServer()
local deadline = time() + 15
repeat
    game:GetService("RunService").Heartbeat:Wait()
    assert(time() < deadline, "Gegner 1 hat die Markierung nicht erreicht")
until leader and leader.PrimaryPart and count == 2 and leader:GetPivot().Position.X >= -40
    and leader:GetPivot().Position.X < -30
rem:WaitForChild("PlaceTower"):FireServer("ChronoRunner", Vector3.new(-53, 0, -23))
"""

TRACE = """
            if not t.MissionFirstShot then
                t.MissionFirstShot = true
                print("MISSION2", mode, "Ziel", bestEnemy.Id)
                for _, other in pairs(activeEnemies) do
                    print("MISSION2 Kandidat", other.Id, "Abstand", (other.Position - t.Position).Magnitude, "Fortschritt", other.Progress)
                end
            end
"""


def build(original, output, close):
    place = ET.parse(original)
    wave = source(place, "WaveData")
    wave.text = replace_once(wave.text, "Count = 9, Interval = 0.72",
                             "Count = 2, Interval = 0.72")
    manager = source(place, "GameManager")
    shot = "if bestEnemy and t.Cooldown <= 0 then"
    manager.text = replace_once(manager.text, shot, shot + TRACE)
    if close:
        manager.text = replace_once(manager.text, "TargetModeIdx = 1,",
            'TargetModeIdx = if typeId == "ChronoRunner" then table.find(TARGET_MODES, "CLOSEST") else 1,')
    parent = next(i for i in place.iter("Item") if i.get("class") == "StarterPlayerScripts")
    script = ET.SubElement(parent, "Item", {"class": "LocalScript", "referent": "RBXMission2"})
    props = ET.SubElement(script, "Properties")
    ET.SubElement(props, "string", name="Name").text = "Mission2Spieltest"
    ET.SubElement(props, "ProtectedString", name="Source").text = CLIENT
    place.write(output, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("ausgabe", type=Path)
    args = parser.parse_args()
    args.ausgabe.mkdir(parents=True, exist_ok=True)
    for name in ("FIRST", "CLOSEST"):
        path = args.ausgabe / f"Mission2-{name}.rbxlx"
        if path.exists():
            parser.error(f"{path} existiert bereits. Bitte einen neuen Ausgabeordner wählen.")
    for name in ("FIRST", "CLOSEST"):
        build(args.original, args.ausgabe / f"Mission2-{name}.rbxlx", name == "CLOSEST")
