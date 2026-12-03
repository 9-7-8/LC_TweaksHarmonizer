using System;
using System.Linq;
using BepInEx;
using BepInEx.Configuration;
using BepInEx.Logging;
using HarmonyLib;
using Unity.Netcode;

namespace TweaksHarmonizer
{
    internal enum Access { Off, HostOnly }

    /// <summary>Makes small tweak mods work together: for each thing two or more of them can do, one setting, written to every
    /// mod that has it, and one mod doing it, so it never happens twice. It has no tweaks of its own and does nothing alone.</summary>
    [BepInPlugin(Guid, Name, Version)]
    [BepInDependency("ainavt.lc.lethalconfig", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("WhiteSpike.InteractiveTerminalAPI")]
    // load after every supported mod, so their settings exist when we look
    [BepInDependency("ShaosilGaming.GeneralImprovements", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("MrHat.NicheTweaks", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("butterystancakes.lethalcompany.butteryfixes", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("ScienceBird.ScienceBirdTweaks", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("uk.1a3.lethalfixes", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("local.SimonTendo.LCLocalFixes", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("mattymatty.MattyFixes", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("umno.QualityCompany", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("LethalHUD", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("TestAccount666.GoodItemScan", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("com.seeya.configurablequota", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("impulse.CustomDeathPenalty", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("Hypick.BetterShotgun", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("TestAccount666.ShipWindows", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("VeryLateCompany", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("mattymatty.LobbyControl", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("ScanFix", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("HexiBetterShotgun", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("ThePotato-scanFixForItemsFix", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("nine78.companyrnd", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("com.malco.lethalcompany.moreshipupgrades", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("butterystancakes.lethalcompany.meleefixes", BepInDependency.DependencyFlags.SoftDependency)]
    public class Plugin : BaseUnityPlugin
    {
        public const string Guid = "nine78.tweaksharmonizer", Name = "Tweaks Harmonizer", Version = "0.1.0";
        internal static ManualLogSource Log;
        internal static Plugin Instance;

        void Awake()
        {
            Log = Logger;
            Instance = this;
            Settings.Bind(Config);
            Safety.Setup(new Harmony(Guid), Config);
            Safety.Try("reading the mod picks", () => Picks.Bind(Config, Roster.Current));
            Menu.Register();
            LethalConfigSupport.TryRegister(Config, "Makes tweak mods work together: set each shared tweak once, and only one mod does it. Does nothing on its own; choices are made at the ship terminal (\"tweaks\").", Logger,
                "General/TerminalAccess");
            Log.LogInfo($"{Name} {Version} loaded");
        }
    }

    internal static class Settings
    {
        internal static ConfigEntry<Access> Terminal;

        internal static void Bind(ConfigFile c)
        {
            Terminal = c.Bind("General", "TerminalAccess", Access.HostOnly, "Who can change the lobby-wide lines (the dropship limit, picking up items before the game starts, the terminal scan) at the terminal: Off or HostOnly. Each player's own lines (keys, inventory, HUD) can always be changed by that player.");
        }

        internal static bool IsHost => NetworkManager.Singleton != null && NetworkManager.Singleton.IsServer;
        internal static bool InLobby => NetworkManager.Singleton != null && NetworkManager.Singleton.IsListening;
    }

    // every mod has loaded by the time the main menu opens
    [HarmonyPatch(typeof(MenuManager), "Start")]
    internal static class MenuPatch
    {
        static void Postfix()
        {
            Picks.ApplyOnce();
            Clashes.ReportOnce(Roster.Current);
            Lines.Find();
            Net.PutBack();
            Lines.ApplyAll(true);
            // the lines' own settings are bound only now, so show them in LethalConfig too
            LethalConfigSupport.TryRegister(Plugin.Instance.Config, null, Plugin.Log, Lines.All.SelectMany(l => new[] { "Lines/" + l.Spec.Id, "Lines/" + l.Spec.Id + " by" }).ToArray());
        }
    }

    // GeneralImprovements reads its keys as your player connects, so set them again after that
    [HarmonyPatch(typeof(GameNetcodeStuff.PlayerControllerB), "ConnectClientToPlayerObject")]
    internal static class KeysAgainPatch
    {
        [HarmonyPriority(Priority.Last)]
        static void Postfix() { foreach (var line in Lines.All.Where(l => l.Spec.Type == "key")) line.Apply(false); }
    }
}
