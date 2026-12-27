// Keep the installed AI's personalities, economy and military rules.
include "aiHeader.xs";
include "aiMain.xs";

void preInit()
{
   // Preserve the standard loader's restrictions for Economy Mode.
   if (aiGetGameMode() == cGameModeEconomyMode)
   {
      btOffenseDefense = -1.0;
      btRushBoom = -1.0;
      cvOkToAttack = false;
      cvOkToAllyNatives = false;
      cvOkToTrainArmy = false;
      cvOkToTrainArtillery = false;
      cvOkToTrainNavy = false;
      cvOkToTrainOutlawsAndMercenaries = false;
   }

   if ((gSPC == false) && (kbIsPlayerHuman(cMyID) == false))
   {
      // The game already chose a target by difficulty and calculated the
      // initial army budget. Recalculate it once if the total changed.
      if (gMaxPop > 200)
      {
         gMaxPop = 200;
         popManager();
      }
      aiEcho("AoE3 Multi Mod AI population target = " + gMaxPop);
   }
}

void postInit()
{
}
