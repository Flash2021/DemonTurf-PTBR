; Instalador da tradução PT-BR de Demon Turf (Steam): os 3 jogos da pasta (Demon Turf, Neon Splash e Tower)
; Compilar: ISCC.exe DemonTurf_PTBR.iss   (antes: a cadeia de ferramentas e ferramentas\monta_instalador.py)
; Troca 224 arquivos (bundles com textos, fontes, imagens e 2 vídeos; resources.assets com o roteiro; level*; global-metadata.dat com os textos do código).
; Originais em PTBR_Traducao\original. Desinstalar devolve os originais.

#define AppVer "1.0"
#define Repo "DemonTurf-PTBR"

#ifdef Teste
  #define MeuId "{{7D2E9B44-0000-4C1A-A3F6-1325900B00AA}"
#else
  #define MeuId "{{7D2E9B44-61C5-4C1A-A3F6-132590011D7F}"
#endif

[Setup]
AppId={#MeuId}
AppName=Demon Turf - Tradução PT-BR
AppVersion={#AppVer}
AppVerName=Demon Turf - Tradução PT-BR {#AppVer}
AppPublisher=Flash21
DefaultDirName={code:GetGameDir}
AppendDefaultDirName=no
DirExistsWarning=no
DisableProgramGroupPage=yes
UsePreviousAppDir=no
DisableWelcomePage=no
DisableDirPage=yes
DisableReadyPage=no
UninstallFilesDir={app}\PTBR_Traducao
UninstallDisplayName=Demon Turf - Tradução PT-BR
#ifdef Teste
PrivilegesRequired=lowest
#else
PrivilegesRequired=admin
#endif
WizardStyle=modern
WizardImageFile=imagens\wizard.bmp
WizardSmallImageFile=imagens\wizard_pequena.bmp
SetupIconFile=imagens\icone.ico
UninstallDisplayIcon={uninstallexe}
Compression=lzma2/max
SolidCompression=yes
LZMANumBlockThreads=4
OutputDir=saida
#ifdef Teste
OutputBaseFilename=teste
#else
OutputBaseFilename=DemonTurf_Traducao_PTBR_v{#AppVer}
#endif
ShowLanguageDialog=no

[Languages]
Name: "ptbr"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Messages]
WelcomeLabel2=Este assistente vai instalar em Demon Turf (versão Steam) a tradução para português do Brasil, feita a partir do inglês, o idioma original do jogo.%n%nVale para os três jogos da pasta do Demon Turf: o jogo principal, o Neon Splash e o Tower. Textos: diálogos, menus, opções, tutoriais, loja, nomes de fases, recordes e créditos, além das placas, cartazes e telões com texto.%n%nFeche o jogo antes de continuar.
FinishedHeadingLabel=Tradução instalada!
FinishedLabel=É só abrir o jogo pela Steam. O português entra no lugar do inglês nos três jogos (Demon Turf, Neon Splash e Tower).%n%nAs vozes continuam como no original, e as conquistas da Steam não são afetadas.%n%nSe a Steam restaurar os arquivos, execute este instalador de novo.
FinishedLabelNoIcons=É só abrir o jogo pela Steam. O português entra no lugar do inglês nos três jogos (Demon Turf, Neon Splash e Tower).%n%nAs vozes continuam como no original, e as conquistas da Steam não são afetadas.%n%nSe a Steam restaurar os arquivos, execute este instalador de novo.
BeveledLabel=Tradução PT-BR: Flash21

[Files]
Source: "arquivos\*"; DestDir: "{app}"; Flags: ignoreversion uninsneveruninstall overwritereadonly recursesubdirs createallsubdirs
Source: "imagens\creditos.bmp"; DestDir: "{tmp}"; Flags: dontcopy
Source: "LEIAME.txt"; DestDir: "{app}\PTBR_Traducao"; Flags: ignoreversion isreadme

[UninstallDelete]
Type: filesandordirs; Name: "{app}\PTBR_Traducao"

[Code]
const
  GAMEDIR = 'Demon Turf';
  GAMEEXE = 'Demon Turf.exe';
  PASTA = '';
  GAM = 'Demon Turf_Data\Demon Turf\Demon Turf.exe';
  GUARDA = 'PTBR_Traducao\original\';
  MARCA = 'PTBR_Traducao\instalado.ini';

var
  Lista, ShaO, ShaP: TArrayOfString;
  ExePage: TInputFileWizardPage;
  StatusLabel: TNewStaticText;
  Mexeu, Pronto: Boolean;

procedure InitLista;
begin
  if GetArrayLength(Lista) > 0 then exit;
  SetArrayLength(Lista, 224); SetArrayLength(ShaO, 224); SetArrayLength(ShaP, 224);
  Lista[0] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\core-managers_assets_persistingprefabmanager.bundle'; ShaO[0] := '5b76de91f56dac469e3f871e96d298b342fdda06'; ShaP[0] := '39b619db6d694111865e342349abc5c28d3f76c1';
  Lista[1] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\core-managers_assets_recordsdatamanager.bundle'; ShaO[1] := 'e9804e37bfbfacd0e428aaec3e2063236ebb744d'; ShaP[1] := '6d24e59d82d4643e7cfe7f21c631256d84b6e1b0';
  Lista[2] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\core-soundsmanager_assets_soundmanager.bundle'; ShaO[2] := '82688687c1a8115f8857e55bc71faf49990d0186'; ShaP[2] := 'caa0e6356993246b5f6a0ddce07809a355ea6e45';
  Lista[3] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\core-transitionmenu_assets_all.bundle'; ShaO[3] := 'f89c4774d0f3f8f8f54cd439d6df880a15724714'; ShaP[3] := 'e1605191454165273ab46e358b7e582ca320ad81';
  Lista[4] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\fontscore_assets_all.bundle'; ShaO[4] := '61ac694a39c740f40e569ef1b5a1db4caf362bcf'; ShaP[4] := '54fb216a6d5b96ab131e7b7994db5c7cc998dd0c';
  Lista[5] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\fontsspecialized_assets_chevyray-magicbooksdf(flat).bundle'; ShaO[5] := 'aa7352bf66b090ac9a5a418065fe3d8fb2fecf29'; ShaP[5] := '4bad560c9a2f16d5254e8a9f9444c8e675924bb6';
  Lista[6] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\gui-dialogue_assets_all.bundle'; ShaO[6] := '7e356de5b140c84983ebf28c87de1ab50e7472e2'; ShaP[6] := '800f44f58fecff5ca4cbc00030897d2df84c9279';
  Lista[7] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\gui-hud_assets_all.bundle'; ShaO[7] := '978ea75fef86acf4ef83eae7a62c36d23a19b08f'; ShaP[7] := '0854fda8845dd125111e33b9957fe73740711e85';
  Lista[8] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\gui-leaderboard_assets_all.bundle'; ShaO[8] := '3b50b2a169e1966a4ef8375e6b0c997ee4ff5481'; ShaP[8] := 'ebc760127b1ea85922648ab5bb0c2cb3b28d9536';
  Lista[9] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\gui-pausemenu_assets_all.bundle'; ShaO[9] := 'd50e5d0dae27f4c4c394fb8b3ff4a8ffd852cea8'; ShaP[9] := '3f0d2cb78093061180e270ebd31edb9f3f12d300';
  Lista[10] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\gui-winmenu_assets_all.bundle'; ShaO[10] := '53151e6544b439cebd1d9d0b5075934e8db7b9a2'; ShaP[10] := 'aeb792ebcecb05fe783086e8ce6f5499d1c0d213';
  Lista[11] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\object-sign_assets_all.bundle'; ShaO[11] := '809616c88b93c55fd4b2135bea22a28362ea188a'; ShaP[11] := 'e57a3211a92446da0236cf085db5a99967210b1b';
  Lista[12] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\object-winportal_assets_all.bundle'; ShaO[12] := '70b2c3fdc0eab54f3f109112d37309f5546e00be'; ShaP[12] := '8bf9e0c752098f61d329adb15f687166aaedf96a';
  Lista[13] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\player_assets_all.bundle'; ShaO[13] := '855c55bb1b5f0f3273501cf63579e6625e2809ad'; ShaP[13] := 'c8ee74d4a1939e578d8cec8ccd58bf8e7e7cc569';
  Lista[14] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_cutscene_splash.bundle'; ShaO[14] := '93c601269299cb6482016500e0115ce9fa3cc37c'; ShaP[14] := 'e2c2f2cc46cf4c3fa7439c64852799afa6e5b4bd';
  Lista[15] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neon_cutscene_bosstime.bundle'; ShaO[15] := 'ac48c0b81191a9600fe9014ac22585491ffa7278'; ShaP[15] := '28257d651cd3a304aad02ed82c7bca7e90fbc87b';
  Lista[16] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neon_cutscene_gamebeaten.bundle'; ShaO[16] := 'bd09ec75de28f624913aab46fc3d6be24a40b38d'; ShaP[16] := '928a86d58a0b40564a815703d7b4bedf2eb0076d';
  Lista[17] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neon_cutscene_intro.bundle'; ShaO[17] := 'b9f46401e394d9d511b93ef404007908812a7524'; ShaP[17] := 'bf4fdb935c9939990278e4c0f507a7fbc8e8e2d7';
  Lista[18] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neon_titlescreen.bundle'; ShaO[18] := '5568a72a0852447b26550c02a7469e66eb7f9aaa'; ShaP[18] := '774d07b39e6d1436b944901b70f34a7daae0f822';
  Lista[19] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neonpanic_level1.bundle'; ShaO[19] := '4ea1c989662841fc288fc650150a84ec44e9c58b'; ShaP[19] := 'ce8214a69ce71810da804bc2c5fd96cbefdd1463';
  Lista[20] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neonpanic_level10.bundle'; ShaO[20] := 'f866e475838ca7fe73f659652bcc38f43267092d'; ShaP[20] := '2a6278dfc54df00e0c7df0fc5d6420702343efb0';
  Lista[21] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neonpanic_level2.bundle'; ShaO[21] := '3951b3372e27bf119c16b744fa901bb407a0ad48'; ShaP[21] := '6afaf685ba79085dee8653bb20e91fdc526150a8';
  Lista[22] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neonpanic_level3.bundle'; ShaO[22] := '604e1bb32903f95305e952cb2fb52b12512f5b2e'; ShaP[22] := '61b0f40e20b377f7987852c85007250d5604a7ce';
  Lista[23] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neonpanic_level4.bundle'; ShaO[23] := '523b88138b048579e110afb245577576691c74fd'; ShaP[23] := '0115179eb4067a5eb1749d488140fa35d6399c5c';
  Lista[24] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neonpanic_level5.bundle'; ShaO[24] := 'b3dfc42b17d87d4ffa32f73a4834e1de3d8392ad'; ShaP[24] := '372d282fa2a6347a7f364563295d65641dcebeb3';
  Lista[25] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neonpanic_level6.bundle'; ShaO[25] := '822b11b1af1ddc2baa7ffecd0b7c866a2ecb486e'; ShaP[25] := 'd9a0684f3659b3aa092a19ba6c8ce9b4bb7c93b7';
  Lista[26] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neonpanic_level7.bundle'; ShaO[26] := '6aa68261bb691f16c01347bc69f80460444783f2'; ShaP[26] := '8b2294654047eaec652f32f5193885388307ba9b';
  Lista[27] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neonpanic_level8.bundle'; ShaO[27] := '57e188e99d873d67a474d0b41c0b0c510fb633f4'; ShaP[27] := '6ff2ddc6a7cafce9071f6d0c0300f5ae72aabc88';
  Lista[28] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neonpanic_level9.bundle'; ShaO[28] := 'f79ab479dfc31f5c252a0a79fafc6a3676ddb043'; ShaP[28] := '0c39233e7b49306a64bb61639d5e13ced17bcafc';
  Lista[29] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neonpanic_level_special.bundle'; ShaO[29] := '4f3b4a4c619822bbbfcccad243671f102ed395d9'; ShaP[29] := '1dc3485112542f2e53838a07c90cfeb7920d6bae';
  Lista[30] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_neonpanic_playground.bundle'; ShaO[30] := '6dfa0e5d5be626dfb19d61184323f7b2a5cba195'; ShaP[30] := '3e65b329bdf98f1d55dafd57b47f63041ceb6ed6';
  Lista[31] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\il2cpp_data\Metadata\global-metadata.dat'; ShaO[31] := 'b5b47c806a54d03823d20547d2c5c54942573531'; ShaP[31] := '101d943688fc9204c1650834ed70ca05744201b6';
  Lista[32] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\level0'; ShaO[32] := 'b788b7a4d70f790ad12fbf390ab83420dab5ffb9'; ShaP[32] := 'd8f0c0e0c09daa67690f46b94452d59237dfd509';
  Lista[33] := 'Demon Turf_Data\Demon Turf Neon Splash\Demon Turf NEON SPLASH_Data\resources.assets'; ShaO[33] := 'c491326c016520779e3137affe50219ed93ca0ed'; ShaP[33] := '973a2db9f7ef5b03d2007a08a62cdd729b998d19';
  Lista[34] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\core-managers_assets_persistingprefabmanager.bundle'; ShaO[34] := '02d0860e1c0a4b82d064423eebe6422d1ec66bba'; ShaP[34] := '3d4a16bcfb3f060c09cd77d34e9754fc68447fad';
  Lista[35] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\core-managers_assets_recordsdatamanager.bundle'; ShaO[35] := 'be9f3f541ab554e9d5de08a52997bd013e707b72'; ShaP[35] := 'd96e750f99c8767c05e8425e0e6957ab4b53e43f';
  Lista[36] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\core-soundsmanager_assets_soundmanager.bundle'; ShaO[36] := '6caa7a28919564779830f4999c154725fd5a76b3'; ShaP[36] := 'a2853f4a423c45cac26865b6eacd731c6db6b348';
  Lista[37] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\core-transitionmenu_assets_all.bundle'; ShaO[37] := 'f3b117b969489fb8ac32f8bd900c4224695d9816'; ShaP[37] := '9d20a0093e2579e110c8c491af75f766ef8922a5';
  Lista[38] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\fontscore_assets_all.bundle'; ShaO[38] := '2b70d058667dba17cb8ed50bc954f674c40238f3'; ShaP[38] := 'be56b8da6d8c8e33703fbf8e915c4cb7cff02184';
  Lista[39] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\fontsspecialized_assets_chevyray-magicbooksdf(flat).bundle'; ShaO[39] := '21061a388f0d19162c22250fb71ae1b39e5284f3'; ShaP[39] := 'd92f1d96abaaf24a1c4540e71efab91d5d6bf15c';
  Lista[40] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\gui-dialogue_assets_all.bundle'; ShaO[40] := '9a84d4d4505eb51bd713cf573c0dcede033063e4'; ShaP[40] := '7df8cee553571bed912065e08cd4c9225ff87dc7';
  Lista[41] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\gui-hud_assets_all.bundle'; ShaO[41] := 'a92137d02dbeb88f7d375b73dbaf1f4471bc9a96'; ShaP[41] := 'fd436500010a00445d3452d7f880b20f1c0ab53e';
  Lista[42] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\gui-leaderboard_assets_all.bundle'; ShaO[42] := '2d0eec8aa8cbb8ae4c0839b6e9736a78cc65bfaf'; ShaP[42] := '305f80b610659fbc2018df32b6a31e64ef2eb958';
  Lista[43] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\gui-pausemenu_assets_all.bundle'; ShaO[43] := 'f7a21f1bbe8f5a61ef030dc366696c6b9fa5bd4b'; ShaP[43] := '2683df3d35bcff3c7a1a06722cc90a8b431a7ca8';
  Lista[44] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\gui-winmenu_assets_all.bundle'; ShaO[44] := '91c1df0fc73089cdbb6d8023361b6b34d7558913'; ShaP[44] := '23491e6cb7a6c87fd612aa5fbcb8d1e0f6307df2';
  Lista[45] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\player_assets_all.bundle'; ShaO[45] := '2d020d44cb784563bb124369554afbba8931e05d'; ShaP[45] := '0d7eab34c3bbe383dbd60516e2e27ca4e403a443';
  Lista[46] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_cutscene_splash.bundle'; ShaO[46] := '366a7e34a5c2c3ef879e16b577ca75badcbb4367'; ShaP[46] := 'fa703f4e5b899ae56d9c519c3989c9562f7b8d9e';
  Lista[47] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_outsidetowerhub.bundle'; ShaO[47] := '647f54359372e07fac4b3015b52a284a56d05dd2'; ShaP[47] := 'fd6e81c53b524a425a26d34ed705cb726c855fda';
  Lista[48] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_tower.bundle'; ShaO[48] := '10c15d8457836672e32848d24139fc160a1249bf'; ShaP[48] := '70b53a7520556431329abbe408f14c145908070e';
  Lista[49] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_towertopcutscenes.bundle'; ShaO[49] := 'c7aa70e8fc0ca4b41d67bf21bc8b65d315854c6e'; ShaP[49] := '28467f01258a2be5c9892a40f5628cd835c66563';
  Lista[50] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\il2cpp_data\Metadata\global-metadata.dat'; ShaO[50] := 'dc1634075604cf150c246326224d163acac12a62'; ShaP[50] := '3b0ba80e97bf29ee737e2d81b5d98db5da2d6fcb';
  Lista[51] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\level0'; ShaO[51] := 'b9d97b91e0d97de2b166f8b29ec5f760d48f4823'; ShaP[51] := '07535a5e35d493052c8096104d57a8440e9538e2';
  Lista[52] := 'Demon Turf_Data\Demon Turf Tower\Demon Turf TOWER_Data\resources.assets'; ShaO[52] := 'a4df636c73a30a80a6c4c7a88f96089a796a9bee'; ShaP[52] := '0d4633fe6400cb11ef2bb4c264d72dfd616a44f8';
  Lista[53] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\arena_assets_all.bundle'; ShaO[53] := '2adfa4699a9865dd98b364eb710bd112c2beb75f'; ShaP[53] := 'db1f71793c88e34d394e8334da479a293abadc46';
  Lista[54] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\core-records_assets_all.bundle'; ShaO[54] := 'fd2f768eff911da8df9066eff2938ae511f5276f'; ShaP[54] := '51a99479ff1fcd3f03d4fa6f380f061f625b4211';
  Lista[55] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\core-soundsmanager_assets_soundmanager.bundle'; ShaO[55] := 'ff273f3a64170cfebdc9955259c12aeb31df62f2'; ShaP[55] := '81c3e4573c142b8f0dc7eccebf9f06409b268720';
  Lista[56] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\core-transitionmenu_assets_all.bundle'; ShaO[56] := 'df9bf0267baf005042b4ddee3265d855f5a8278f'; ShaP[56] := 'd8bab584f9108666425e698c1a6d5ca7e0fd09c4';
  Lista[57] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\data-dialogueportraits_assets_all.bundle'; ShaO[57] := '80256fa5680daadebc3b91c4132921e2b998759b'; ShaP[57] := '040e774cf7bb28c4c0d6c7e2106b1a0887748050';
  Lista[58] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\decorations-apocadesert_assets_houses.bundle'; ShaO[58] := 'fa888d39da30a71681a6e5277b122dd4988e0e27'; ShaP[58] := '951eceec725a754fe6b3bbdcbfd48aff08b21e6d';
  Lista[59] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\decorations-apocadesert_assets_special.bundle'; ShaO[59] := 'bd315c0a33eb709a6700b3636ee0a0b45aee7390'; ShaP[59] := 'd047a34397aa3dfd500330b3ee0be27fdec68139';
  Lista[60] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\decorations-armadageddon_assets_special.bundle'; ShaO[60] := '65a74105e9177f34315271f29cd6eee34f9ddbf0'; ShaP[60] := 'e046d31790014ad753fb0f6014a0e92c51235fff';
  Lista[61] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\decorations-forktown_assets_humanoidobjects.bundle'; ShaO[61] := '5111b82bba4a8ba4b91d1fbe6f6f5ea2b828ee42'; ShaP[61] := '249dbd6289c19e1436179d4b253c655a36271738';
  Lista[62] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\decorations-forktown_assets_lair.bundle'; ShaO[62] := '51816e0b8769e1c50df76b2eae9778b7d656ecb4'; ShaP[62] := '1437f5879370d6bed2960d8c53a82bf5b62178dd';
  Lista[63] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\decorations-forktown_assets_rooms.bundle'; ShaO[63] := '9dd71b96259bfc84d67072e29add731ee3c29f0b'; ShaP[63] := 'abfb6d8c55fe49e5a0c2deba51122d7bd0c68113';
  Lista[64] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\decorations-forktown_assets_special.bundle'; ShaO[64] := '8f72ece230bddf138949d5911fa9aae3dd8acbb3'; ShaP[64] := '9a0284ef41fb9254e567a530c469462f7de39802';
  Lista[65] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\decorations-peakplateau_assets_special.bundle'; ShaO[65] := 'a98e9a3c158f4ba9534bb91104fa83d3310ee28d'; ShaP[65] := '1cb03c388127f7fb966430a36b3564b7b03b4284';
  Lista[66] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\dialogue-core_assets_all.bundle'; ShaO[66] := '09aec5fec96aaf32df50d9873fad5a167f8d4d1c'; ShaP[66] := '744f6dce47f547569356da156285ad63e76cd14b';
  Lista[67] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\dialogue-forktown_assets_all.bundle'; ShaO[67] := '989e8737c26e7d4bcb006a45512a28e617f791c6'; ShaP[67] := '6c95937fa2c78d52cf5104769a52eddd6dc55678';
  Lista[68] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\dialogue-forktownspecial_assets_all.bundle'; ShaO[68] := 'daeffb56b6a536bd41d4a8e1d284fe9805e4a5ff'; ShaP[68] := '5ad40da324d4a72bff3af06823f808244eda4d5c';
  Lista[69] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\dialogue-turf1_assets_all.bundle'; ShaO[69] := 'e06512574c9dc1b6bb0afc9cdd1cff6562aa582c'; ShaP[69] := 'd123ffddfa6c23220958bba391d03e3b5fb60269';
  Lista[70] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\dialogue-turf2_assets_all.bundle'; ShaO[70] := '0cca89ee9e9567b95d958b179482350d0eba7c40'; ShaP[70] := '4471f55e782f4993ca3e17afd0108d1ed6e32f7e';
  Lista[71] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\dialogue-turf3_assets_all.bundle'; ShaO[71] := '36555d2e58e8a01dffc760c29963bb5a8e21bf78'; ShaP[71] := '26a1f9a1e668cdf7b830cbd5bbdb1e2bbaafa284';
  Lista[72] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\dialogue-turf4_assets_all.bundle'; ShaO[72] := 'c27cd5836c9126f5a37bb5f55da9b2958565573c'; ShaP[72] := '1edd359b39e149e67ff97e22392c5fd01e391587';
  Lista[73] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\environment-forktown_assets_all.bundle'; ShaO[73] := '9f3b3fea1e9d7493831ab5a13e1379a037230236'; ShaP[73] := 'c642b288280ac90020dede7124923d141c37b98f';
  Lista[74] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\environment-forktownrooms_assets_arcadequest(can).bundle'; ShaO[74] := 'bc47d0ed1845496d97501a2c7a56209d01745cd6'; ShaP[74] := 'e3ba73d6d567c5b813d544c59cae32169aacd217';
  Lista[75] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\environment-forktownrooms_assets_batterythiefroom(house).bundle'; ShaO[75] := '9aca1d8650bcd1dcf6fd6a130fa37a103443747e'; ShaP[75] := '0c598e4596be94bfbf2c1ced7979316e00141e38';
  Lista[76] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\environment-forktownrooms_assets_beebzroom.bundle'; ShaO[76] := '7162fecdc0a8b08a9f5ed044b6ea0af3db88297a'; ShaP[76] := 'b6fee54abb6f43de0fc8d69cf3f683f414d21aba';
  Lista[77] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\environment-forktownrooms_assets_cosmeticdyeshop(house).bundle'; ShaO[77] := 'eefebf613997606fa0566ae501ea4fce3f6b475d'; ShaP[77] := '9ec38c6a5f7cc8a2ed7b6faa53be2a6f739ebd26';
  Lista[78] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\environment-forktownrooms_assets_minichallenges(house).bundle'; ShaO[78] := '914a826601c8eb5a561ace8d222b1851af7ff2c9'; ShaP[78] := '5b899df9e4a55278ba64a41f0ea69b92c2f1e8ff';
  Lista[79] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\environment-forktownrooms_assets_modshop(mug).bundle'; ShaO[79] := '01af6add840de3cbce912cb4ac3393ccf70835fe'; ShaP[79] := 'b52b87646bee74b79bcaf01d5e2c952cd5a89af5';
  Lista[80] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\environment-forktownrooms_assets_petshop(house).bundle'; ShaO[80] := 'c610dbfabc8ecf718a614b4a42c4de0e67dff95d'; ShaP[80] := 'cbacdd14c02ff59478d066a3a62c38de95f2609c';
  Lista[81] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\environment-forktownrooms_assets_photohuntquest(camera).bundle'; ShaO[81] := '93b8f23fb3fb23de26862a76240e3d16d22d6ef0'; ShaP[81] := '39dd4ea188e62a8cffe2e923c5286ca29fab5de2';
  Lista[82] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\environment-general_assets_all.bundle'; ShaO[82] := '6aae09a62d4bc4aa5ec6ae8499b7a1ec9a9a4cee'; ShaP[82] := 'f7163ec214fb4e1a6f5feff11966d73d75ec6b77';
  Lista[83] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\fontscore_assets_all.bundle'; ShaO[83] := '04974658af5889d71dad95a1c3fe85243ba746e9'; ShaP[83] := '38880d7204c6a58260db28c05ecc4d8bedfb0793';
  Lista[84] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\fontsspecialized_assets_assets\images\fonts\chevyray-magicbooksdf(flat).asset.bundle'; ShaO[84] := '1ee359c28a24f382510c9354d73c2909bcbb1490'; ShaP[84] := '74a4a40bb00879a56b14682e24615570e1140eb3';
  Lista[85] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\fontsspecialized_assets_assets\images\fonts\chevyray-magicbooksdf(neonglow).asset.bundle'; ShaO[85] := 'e8c70b71c13578473f624440459bf2933721d3dc'; ShaP[85] := 'da87787bbb3156388783ae514bdea1964e4cd30a';
  Lista[86] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-arenamenu_assets_all.bundle'; ShaO[86] := 'fee1e1fd46a9380fefdfd2fe1e2e8b62781081cd'; ShaP[86] := 'ed3fe59ec93eee8abfb7657f9df0a9207dda994e';
  Lista[87] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-batterythiefmenu_assets_all.bundle'; ShaO[87] := 'd2c7587c4f4ae9a7600b5c781dedeadcc626b326'; ShaP[87] := '1ccbcfcd05a1fd96d74762154f6414ebe96fae9a';
  Lista[88] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-dialogue_assets_all.bundle'; ShaO[88] := '6159659773ce91656c1b7f34fe1203e87888c1b1'; ShaP[88] := '704464a5c6462a3501e3c4bc5fb5f706635b6e65';
  Lista[89] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-documentationmenu_assets_all.bundle'; ShaO[89] := '16e4dd1d8085cb8fd77809dc047407c61fba0cd1'; ShaP[89] := '2189abc4c1e928816f83d84c42052e00041cb994';
  Lista[90] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-dsgmenu_assets_all.bundle'; ShaO[90] := '47351189e23efd867e8240c3267020676a798456'; ShaP[90] := 'e9c654e1647a46d4edf728cfa29a288ebcbe605a';
  Lista[91] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-dyesmenubuy_assets_all.bundle'; ShaO[91] := '143323d5e50f2e4a40944d38a39b99cf75dd085f'; ShaP[91] := 'd27522b5f05765e838de1cf002ecbd08fdfef943';
  Lista[92] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-gameplayhud_assets_all.bundle'; ShaO[92] := '13aaccbb4b78f4942947d3ac4d4b12ea305bca0c'; ShaP[92] := '4991da46148423b7138e0987954cbd71d4bd06c2';
  Lista[93] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-leaderboard_assets_all.bundle'; ShaO[93] := 'eb5c56afccb3c54998524d97f12021b2328e4532'; ShaP[93] := '07b63a2e3385389bc33b7be06a457daaae8af532';
  Lista[94] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-minichallengesmenu_assets_all.bundle'; ShaO[94] := '2d56d7dff63530dda448f82497bea24da07c4da4'; ShaP[94] := 'f9d44a6c30d57fab475563e5010e98c7fed240cc';
  Lista[95] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-modsmenubuy_assets_all.bundle'; ShaO[95] := 'c542d70a459211e4d4b3ace7a6e1e1264ed2603c'; ShaP[95] := 'a8745a9faa1517e7e6fdaf079984d1f21c8fc9ce';
  Lista[96] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-pausemenu_assets_all.bundle'; ShaO[96] := 'd01c8973abe3bb45b08d0e4ac6f7c05b7ccba517'; ShaP[96] := 'b4e14c4ef5b0ce7a4923f0ed821edb623d1cd0e1';
  Lista[97] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-petsmenubuy_assets_all.bundle'; ShaO[97] := 'c6a5bdec3ccd651ae29e847fe90e656cfa7ba4e1'; ShaP[97] := '95265c8d27167c06c95e765e6c13604908a14702';
  Lista[98] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-petsmenuequip_assets_all.bundle'; ShaO[98] := '4535adafbca48301b35dfd7db9d79e5f0114cced'; ShaP[98] := 'f585d0380c72d647dd0eddcd5f6debce09519a06';
  Lista[99] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-photohuntmenu_assets_all.bundle'; ShaO[99] := '1160511fcc7f3dfa5742ad8c633a9c5316131453'; ShaP[99] := 'c81bf3a78200af0721ea789ccbb14bc6f0c17e63';
  Lista[100] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-photomode_assets_all.bundle'; ShaO[100] := '7a386e4d369b81b2d52b1953880259a2b08da63f'; ShaP[100] := 'dccca38daed00cd93fdbb004495acd05272f84e0';
  Lista[101] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-racehud_assets_all.bundle'; ShaO[101] := 'b360f4dc2e5cad88a209e95728f0545428f311c7'; ShaP[101] := '07e2ec5b5e8271cd933fae0f474db9c8a051e732';
  Lista[102] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\gui-winmenu_assets_all.bundle'; ShaO[102] := '11a588f85f25618e9fb3910cf525cc3d00f61a25'; ShaP[102] := '63720feb0164ef00659eb1fa83779ac452afb2ca';
  Lista[103] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\managers_assets_all.bundle'; ShaO[103] := '69b2a1f3d39b011b90ebbebb3c881ea58e180f29'; ShaP[103] := '24ffec3079ad2f31328186c505d29bb7eb7a3f2b';
  Lista[104] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\materials-graffititurf3_assets_all.bundle'; ShaO[104] := '7a01c0dd3ae25cf88c26728b1b0d16dcd7149be0'; ShaP[104] := 'b1c83487104299e4a3d88480701c1a055ffc6d2d';
  Lista[105] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\materials-postersturf2_assets_all.bundle'; ShaO[105] := '1620d720cdae681a0a9dd2f46f86a31cc0c05719'; ShaP[105] := '3b5fa9a9664322ec0eb237918234d4c1f2ef82ea';
  Lista[106] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\misc_assets_persistingprefabmanager.bundle'; ShaO[106] := 'aea29826224ec8472846f842023b229fdffbc34c'; ShaP[106] := 'a9db04844dbdbfaafdd01e08ba222a077a7c76f4';
  Lista[107] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\npcs-yookalaylee_assets_all.bundle'; ShaO[107] := '5f627ab89219854004fc6680a1b333ccf93ea004'; ShaP[107] := '41cc23432f4348563c63b6e6cabb06d4542443c7';
  Lista[108] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\object-checkpointhinttutorial_assets_all.bundle'; ShaO[108] := 'd201e36e8a810f971d51184857812a169d022c7e'; ShaP[108] := 'ae240926a057f93255b4707d7735e05e33a92f52';
  Lista[109] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\object-computerterminal_assets_all.bundle'; ShaO[109] := '79a9be12749c55bab8cc50f56871ccb77b3662ed'; ShaP[109] := 'cd9b7c36ce7ea738835d5ca6c256f8b0541efd83';
  Lista[110] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\object-teleportdoors_assets_all.bundle'; ShaO[110] := '67286df7ac53ea930a9de4b3ae841394dcf871af'; ShaP[110] := '9e3e1f165b7f6b9bede00baba1cc387cde30f447';
  Lista[111] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\object-tutorialsigns_assets_all.bundle'; ShaO[111] := 'e31449ac2a614aea674195dc0fb3ba446aafac5b'; ShaP[111] := '92cbf195a4d00117ab8b621f1ab46954b84d08b4';
  Lista[112] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\player_assets_all.bundle'; ShaO[112] := '641c11eba2a06a52b187bdb842f696ff2a10e4bd'; ShaP[112] := '521e2591c0b37f2d579e72aaebe061688ecfeb6a';
  Lista[113] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\prefabs_assets_all.bundle'; ShaO[113] := '20cbad516e50a809d88efbcd4a9961d77135f4a3'; ShaP[113] := 'bc63de0ac0a4dd5bdc7dfabab714feba8c29bc20';
  Lista[114] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_apocadesert_level_arenacity.bundle'; ShaO[114] := 'cf4e2ebbc97c44e90e19d783e5de39989b6c60c2'; ShaP[114] := 'beebb1bbcb1731bff6137688a7f1fc4d3d87698b';
  Lista[115] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_apocadesert_level_boss.bundle'; ShaO[115] := 'f51b6c51da6f3dbc85e0f572e870e440e27837aa'; ShaP[115] := 'a407404880c8bc26f920218036af21e357163ea0';
  Lista[116] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_apocadesert_level_burgstash.bundle'; ShaO[116] := '42f8c2b4a457e79903e2b491c04a76f6eed8b591'; ShaP[116] := 'fcdb9ce918525f4e6599787efdba2a49471b31d6';
  Lista[117] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_apocadesert_level_cavedwellings.bundle'; ShaO[117] := '28dbab1cb9ebc23d00b0122528e9287d4795f778'; ShaP[117] := '9d028c797110448d8d5147907d00c768e17980ee';
  Lista[118] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_apocadesert_level_flowergarden.bundle'; ShaO[118] := '8dc4f710a94f87634812eefcd3bc6034790ac18a'; ShaP[118] := '7293eb06454031d8d814c7461afdbbb0bb457e75';
  Lista[119] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_apocadesert_level_grandcanyon.bundle'; ShaO[119] := '977b6ebec8041269b4cedec5cbcfc29dce017318'; ShaP[119] := '1bdb75384d2c43870970708e027ba63bea83a8bf';
  Lista[120] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_apocadesert_level_intro.bundle'; ShaO[120] := '91d19a057aa916abcf7784a570f9d7adcb0c74f6'; ShaP[120] := 'abc0bc7efd8a0b27b4ff3635b3c0ddbc0e80a8bc';
  Lista[121] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_apocadesert_level_ravine.bundle'; ShaO[121] := '758154f4c78aeffa3831513e3967ab6558c00f1f'; ShaP[121] := '2b157e94702c763d50b5e454af90ee734daa246c';
  Lista[122] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_arcades_level_1.bundle'; ShaO[122] := 'a5abd3146094c952e9ce3fd3ebd55d29429020c4'; ShaP[122] := '3cb84f65c90c721b1ee725134a2650e8a6bb7e14';
  Lista[123] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_arcades_level_2.bundle'; ShaO[123] := '690582ac6b68214d9083a48c08d78f97e8b0ea24'; ShaP[123] := 'b78cc649c77967430690d702069e426b4fa77e02';
  Lista[124] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_arcades_level_3.bundle'; ShaO[124] := '98de5c283c3e7877ab2e251a549395d134868a0e'; ShaP[124] := '0b281ed4138812fabc120c904ffb4ababdc5d586';
  Lista[125] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_arcades_level_4.bundle'; ShaO[125] := 'a878afeb99a018a5c4cb6d63f51c76f339532b0b'; ShaP[125] := 'ad3f04d38dc84fba1d919c65305cf8c2c202a2be';
  Lista[126] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_arcades_level_5.bundle'; ShaO[126] := '0d42c871b314f7c3e9747bbc77c457f919eb47c0'; ShaP[126] := '1e94b6a6f38846497b0c2dd2af772994a228df8b';
  Lista[127] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_arcades_level_6.bundle'; ShaO[127] := '57d33b5238fe2c699c6345fc315c06c574247237'; ShaP[127] := '7fa9a172504780b3d4cd834cefcaaa6e7dfce2dd';
  Lista[128] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_arcades_level_7.bundle'; ShaO[128] := 'c8543ade8878e925e269368c583d01e0c99a5e18'; ShaP[128] := '560af5eeb6983524cac44713ffbf3c7997d74b03';
  Lista[129] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_arcades_level_8.bundle'; ShaO[129] := 'dd79d7887330826c00828236a37bc321ce1a8d9f'; ShaP[129] := '82fb08b3a7c571cb0ecac2aa8d30f482eddc8ff4';
  Lista[130] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_armadageddon_level_bay.bundle'; ShaO[130] := '341b84a45b956d505a1252ee66f53523ec28b684'; ShaP[130] := '7b263eef4858a6d322ec42ec6d6e60fecdb04184';
  Lista[131] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_armadageddon_level_boss.bundle'; ShaO[131] := '69581670e7510abd1de795bd42995c70a9077de4'; ShaP[131] := 'ae33ba7b928b2323fe19291dbb2932cc9132179d';
  Lista[132] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_armadageddon_level_intro.bundle'; ShaO[132] := '05f2b35cf7d2af226961ead9cc45d12c8b78ad77'; ShaP[132] := '6d1b2ed96bd5c597802a00d18fa750471ed4e9bb';
  Lista[133] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_armadageddon_level_porttown.bundle'; ShaO[133] := 'f96919bb0afc06576ad212e767e47f59887800b8'; ShaP[133] := '0886b973a7c939e249c1218eb762e5503e87a144';
  Lista[134] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_armadageddon_level_sewer.bundle'; ShaO[134] := 'fd52e76e63a3205d801d80a4d890d3acc3e618e3'; ShaP[134] := '10cd11428815f9da1462cbe4fc19fcae2fed0f46';
  Lista[135] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_armadageddon_level_tides.bundle'; ShaO[135] := '0331938f37753fa14ca3c0d1c050e7b734677075'; ShaP[135] := '2de7b2cb2b64224d98c72940be190162f53ce099';
  Lista[136] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_armadageddon_level_volcano.bundle'; ShaO[136] := '132f379ed8a4e920448f4dc54ecc4719edfa29f8'; ShaP[136] := '70f3db01ee2b28960da77e478410607a558fcd31';
  Lista[137] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_armadageddon_level_waterfall.bundle'; ShaO[137] := '6deccf884ebdea95b7947fb7f43d767863965383'; ShaP[137] := 'a29ddff375645bf5455145ed7c2b4370e9304721';
  Lista[138] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_customlevel.bundle'; ShaO[138] := 'e46f79d478704194abaf1e7667d9e87220fd02a8'; ShaP[138] := '7c54f70914b6274d09b5a2117325240a7283b8d1';
  Lista[139] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_cutscene_credits.bundle'; ShaO[139] := 'f10d7a96ef75bd06a21c73277dce5c76415c1d8e'; ShaP[139] := '5f284f861908ddf124b6a22a343c09b9737c588a';
  Lista[140] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_cutscene_dkunlock.bundle'; ShaO[140] := 'ac5d4b371511da449d68c6b5bcb3ae5fa40b9851'; ShaP[140] := '6e310da79c5f7c1296f84a064c366a1259f6c367';
  Lista[141] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_cutscene_intro.bundle'; ShaO[141] := '494cd0ecdc316aaf25eb9e772fab20e50f3c214a'; ShaP[141] := '07295047108f154b218951fd204221ebf9e46205';
  Lista[142] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_cutscene_splash.bundle'; ShaO[142] := 'beb6de3a1ecaf79d8d72d8512cc880d7c50364f4'; ShaP[142] := '8367802c1eb905b85d05a9dab56431fbebf17a50';
  Lista[143] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_demonking_boss.bundle'; ShaO[143] := '0e00379d981cf0460f1608221a88fd9802737d96'; ShaP[143] := 'a23716feece719b11ed71e76eab17b71c1d0bfb7';
  Lista[144] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_demonking_level.bundle'; ShaO[144] := 'c8d7daa275f1f872f10a12b2714fd477e616f8bb'; ShaP[144] := '6a9a2c6bae3397a2a2167843eea662a78b2626cb';
  Lista[145] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_demonking_vault.bundle'; ShaO[145] := '51d6c9cb5e82248c564f0f93a00e6b33b85233ed'; ShaP[145] := '8eb57cd07063b5ef58a84e851c3bf4179660be51';
  Lista[146] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_forktown.bundle'; ShaO[146] := '8b57d4529f2c08c722a96272f198dafee7710397'; ShaP[146] := 'c5eb6377d6276c7865dbdbf9499e58c1e4614a7d';
  Lista[147] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_forktown_demonkinglair.bundle'; ShaO[147] := '65d28c5c2281cd15f67c976c05ddb2b7947fb32e'; ShaP[147] := '3f04e76c086b141420aa5519ad03b9045321e9d9';
  Lista[148] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_forktown_turf1.bundle'; ShaO[148] := 'ffab1942cd0f48842ce7350209f001cee53a37c3'; ShaP[148] := '9c1f69487260759536a8326f7a79cb1c5ba6452b';
  Lista[149] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_forktown_turf2.bundle'; ShaO[149] := '4250a618fc579ea6a21f780f8b173b75512d1a8e'; ShaP[149] := '99813c5d46cd416b8b04c03b6b515d6b536d62b1';
  Lista[150] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_forktown_turf3.bundle'; ShaO[150] := 'df85aa13218adc602e1ed960e09b9fb7ac71dd94'; ShaP[150] := 'fc31a22f19a9949a13e304043dcb4796d25fd807';
  Lista[151] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_forktown_turf4.bundle'; ShaO[151] := '50fb20883a0c2fa9473930b354ea488f7282b242'; ShaP[151] := '03834f908bf6eeabfc7322662e738a00d1207b25';
  Lista[152] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_menu_customgames.bundle'; ShaO[152] := '169372b4f778d7206e1612b4f4bf582c27d2a17b'; ShaP[152] := 'f1daee176f2aba75785960aaef0886fd8b3a1cbd';
  Lista[153] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_menu_titlescreen.bundle'; ShaO[153] := '68687d1c668fcbb556d8d972cfab3c7360b65aab'; ShaP[153] := 'a45617238e6fce873798d621e7c86b4703e3e493';
  Lista[154] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_movesetrecording.bundle'; ShaO[154] := '403e0b72155e0750b073ef0b460f1dc77d1316a2'; ShaP[154] := '2a3d72df73d257b7f1c0b90fe6f846307a7dbd90';
  Lista[155] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_newneocity_level_boss.bundle'; ShaO[155] := 'bd57acef047ec678e40bab86d5c3d0ec0d1d7958'; ShaP[155] := 'e4f54c36577823d031fc7ec81bc5795333cb6b16';
  Lista[156] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_newneocity_level_construction.bundle'; ShaO[156] := 'cc1c9bca1aeb37e8283a29bbe48b99b4f8103eae'; ShaP[156] := 'a2bdd7bcbb6eb81ab64d8d407aadd633f5be7b5a';
  Lista[157] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_newneocity_level_highway.bundle'; ShaO[157] := '4c4df3317ce34a832e67949fad953f99bd779c2d'; ShaP[157] := 'aa518228d56de0c8514c58eb0c974a12ac3f6392';
  Lista[158] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_newneocity_level_intro.bundle'; ShaO[158] := '89be42661761116e140bea1a66f51848e59ed2c9'; ShaP[158] := 'd4b88da7e33a5611ae72e3f83bbd7371ccbd603c';
  Lista[159] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_newneocity_level_rooftops.bundle'; ShaO[159] := '522fec0f270537a1f1e6a26e9da5202509c150a0'; ShaP[159] := '72ed4327dd430745f3cc0c087497847bb785d016';
  Lista[160] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_newneocity_level_shopping.bundle'; ShaO[160] := '32a5582dd0a46b4059f8d4f045d6a1a53adffa1f'; ShaP[160] := 'b86d6500d10e0a32eecfdb25b9713e5b376b4843';
  Lista[161] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_newneocity_level_skyscraper.bundle'; ShaO[161] := '15839e7bc218c11c16e94313fb970680488a6cc5'; ShaP[161] := 'ec66d5af357e4332c313467c844d2cd88cb83bf3';
  Lista[162] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_newneocity_level_subway.bundle'; ShaO[162] := '839d05f9eb1d3c56c8d359a6563ba407fa5c95c4'; ShaP[162] := '2c1d5319539bfbf94b8955a02a0bd6bda04acc16';
  Lista[163] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_peakplateau_level_ancientruins.bundle'; ShaO[163] := '16a6fe4bfe96b97bc26f7e0dfe657e5be2ead591'; ShaP[163] := '2aa7316bbe6c13ea2e83c1b717bbdf1079de40e6';
  Lista[164] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_peakplateau_level_boss.bundle'; ShaO[164] := 'af71525a4a31a73e41ed1fedde8be26af4a5cb54'; ShaP[164] := '9b8e56a17117811a8b51e1ad44b2c50404a14567';
  Lista[165] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_peakplateau_level_clifftemples.bundle'; ShaO[165] := '993de2814aec9cd331ac35f2305aee5037296b69'; ShaP[165] := 'eccca84a5c641313a01a398053a63493c7ab0e2a';
  Lista[166] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_peakplateau_level_hangingceiling.bundle'; ShaO[166] := 'fde1464f4a323b530088ddda3e380ffa0cf66edb'; ShaP[166] := '2207cb4af036d419e62b44733861aaae53217d4b';
  Lista[167] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_peakplateau_level_icecave.bundle'; ShaO[167] := '00d3c2575c1b017233bb201f91f80dfce7927421'; ShaP[167] := '4eea0b635b6d661e54f0846b8dce0197311df8f9';
  Lista[168] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_peakplateau_level_intro.bundle'; ShaO[168] := '67f8b314ddc31fec5755bce351eeb63e435959a3'; ShaP[168] := '965ef0d96fc156ff396e5c235760cab25dcd25ab';
  Lista[169] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_peakplateau_level_skipiste.bundle'; ShaO[169] := '2989d1eae3f8fc1b3a6a21be00705ebf0c603f89'; ShaP[169] := 'e215d2735d5fb97bcc67efff5ea6113d0175103c';
  Lista[170] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_peakplateau_level_snowywoodlands.bundle'; ShaO[170] := 'f1b7357b1dcd51f80c3985aa3ca8a887e42cf700'; ShaP[170] := '82383d1f6f49928e60c4b2609a0e0f687b6ce57e';
  Lista[171] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_demonsoccergolf_1.bundle'; ShaO[171] := '2b26002aff5f738e8f1b29b966d74761b0cec249'; ShaP[171] := '3376f3bf7d580812d44f5555639c7a86bb288839';
  Lista[172] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_demonsoccergolf_10.bundle'; ShaO[172] := '08aa4c201e3db696fe9b2ff0de236237c8953d33'; ShaP[172] := 'aa25db10d9b0b4de095374f94d75ac402252be36';
  Lista[173] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_demonsoccergolf_2.bundle'; ShaO[173] := '770c72736d5f8b8b5150374e21e7f186be02f95a'; ShaP[173] := 'a04ba0485e08825173ac8b8598cf96eb6e3d86b3';
  Lista[174] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_demonsoccergolf_3.bundle'; ShaO[174] := 'c2a260172a6fb0873b76a05ed475f4bef76c8173'; ShaP[174] := '367e5d5d9fd296426498c63ef39e8c5c01c88099';
  Lista[175] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_demonsoccergolf_4.bundle'; ShaO[175] := 'd87efce0d6fe2adb2208459914a418b3e2d7c304'; ShaP[175] := '41b2ec3d03f2a562461d64cbe1b41cb411aff258';
  Lista[176] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_demonsoccergolf_5.bundle'; ShaO[176] := '06b827b5a292a9328b4fe5fcc6f36f64a0c297d0'; ShaP[176] := 'ae70bda58a9da1456436657bb65b221f2f463854';
  Lista[177] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_demonsoccergolf_6.bundle'; ShaO[177] := '8641cd29df9856244c3d350e30126222138e2b6d'; ShaP[177] := 'de1b51bdde0b368686e15d603b1820c344586b2f';
  Lista[178] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_demonsoccergolf_7.bundle'; ShaO[178] := '6d219a8f5611e2513793bf18c679b5a8b0d0c774'; ShaP[178] := '0a5c709c574d6bc5cac4177291961d850c17d3d4';
  Lista[179] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_demonsoccergolf_8.bundle'; ShaO[179] := 'e4c02383159c24d5bd664b5c731b5fb259b6331a'; ShaP[179] := '9ed24b724cd8f5c0ffbcf0d7b937234dd821f213';
  Lista[180] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_demonsoccergolf_9.bundle'; ShaO[180] := 'da6a53d1e012f1b2451630860089cd6322cab03a'; ShaP[180] := '315cd14dc00d8f025a6d79f4cdfbe435bec712ff';
  Lista[181] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_1.bundle'; ShaO[181] := '455d9ae37d74302bc075d5c61b22d0321455c1d7'; ShaP[181] := '508f5d552549d699c893c0ac7b680190ce219e9c';
  Lista[182] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_10.bundle'; ShaO[182] := '6803243b02fd04433691a723096bc36d2426f7ce'; ShaP[182] := 'f23f8053c1e9a137193c2f11bb060fac5040ef95';
  Lista[183] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_11.bundle'; ShaO[183] := '7a2375f0af48b282a77c4fef7ebe3ae532c881b0'; ShaP[183] := '851a4e82577536a3844135697f662e93ade3367a';
  Lista[184] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_12.bundle'; ShaO[184] := '229eb7742c678abe5dff2632e81b62d4df9b6a27'; ShaP[184] := '4a06a8570cd1cf238914e1b4dea28e4ce74118b7';
  Lista[185] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_13.bundle'; ShaO[185] := '85a0a6577b8ee386ee054b5ae49da320af4e23b8'; ShaP[185] := '37390f154c5c002642684a13e700cfd7e1685470';
  Lista[186] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_14.bundle'; ShaO[186] := 'a92795a629502e11d03e82f5004eba176c53b443'; ShaP[186] := '0d06f5c27378d19c13c1ea2504ff8b8019eb3ff3';
  Lista[187] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_15.bundle'; ShaO[187] := 'f088efba278704cb9b4888daee4ee70a507f0947'; ShaP[187] := 'fa88547f2dca68dba447e035fd7cd61f271ec169';
  Lista[188] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_16.bundle'; ShaO[188] := 'bb98f33fc2fc2563d7192b0f39a88ccd1796e2fa'; ShaP[188] := '344be11d28caa13f2cfefc76ef85ecc507d15d67';
  Lista[189] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_17.bundle'; ShaO[189] := '59791d3d32b15ee268f77c6f1a48862d1858fc82'; ShaP[189] := 'ff619acac61e024611f078abba99c1a856f38c4a';
  Lista[190] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_18.bundle'; ShaO[190] := 'f68ab92ff1fc2d08485f97359e4638559a6c20f6'; ShaP[190] := 'b396ad9b21200b47ad202ce5e57951ce898c3172';
  Lista[191] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_19.bundle'; ShaO[191] := '770a6fe59d08cc599599b211c17e6bc2e3bf7049'; ShaP[191] := '2ffdb3c2ea9d2fe75e5c04f30825d93477bb7355';
  Lista[192] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_2.bundle'; ShaO[192] := '77f6fdcbed8c31d88d481a058a71b3eaae86409f'; ShaP[192] := 'f417b855ab31488d7db1f8922102ea65caf56714';
  Lista[193] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_20.bundle'; ShaO[193] := 'a403c40fbbcb8b3c5627dcf44a31c5ca8e9f2087'; ShaP[193] := '782f7b94184907d774682338563a990a6d2dced7';
  Lista[194] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_21.bundle'; ShaO[194] := 'bdb80c2c53b081d7ebe38c1b3292a7a3caf48686'; ShaP[194] := '9c39566d7b38b862a9a8f2251546c685b33314ac';
  Lista[195] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_22.bundle'; ShaO[195] := 'ed0a9dce5742e075fb42aeffff40f09937feead9'; ShaP[195] := '8b9259e77a5893093b4c16408e5920abe99e6bd2';
  Lista[196] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_23.bundle'; ShaO[196] := 'a0eed0bd1a2c1345168adf1971c7ebbc05d5358b'; ShaP[196] := '251914c6323ce87bef8097c81c7a8948e783c589';
  Lista[197] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_24.bundle'; ShaO[197] := '40dc02bf2fd3a68ce0396092fc3558d508c40984'; ShaP[197] := '543dab87e64ab86c2fc28ad09ad4ffcf7de0cccd';
  Lista[198] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_25.bundle'; ShaO[198] := 'd31de03ed77c01f28af68a8eb045234149bb2339'; ShaP[198] := 'fba2ecc15a48ea5bee3127d1ed0045034e31fbc0';
  Lista[199] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_26.bundle'; ShaO[199] := '762dce883efe55937421f1359d5691e7073345de'; ShaP[199] := '84a109538e5fd6aa08c026fcb166ebfab34fc277';
  Lista[200] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_27.bundle'; ShaO[200] := '865adaa30e3c93c1c27b76d914f2424b9720213d'; ShaP[200] := '7f03b297ffd7fcf2f4c9be4d80973ccac0e22c2d';
  Lista[201] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_28.bundle'; ShaO[201] := 'c53bd8915eada680d4e85cc0b342ab6c7b99240a'; ShaP[201] := '32f31fbdab8bfd65410a9fe06f5614555b47f7dd';
  Lista[202] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_29.bundle'; ShaO[202] := 'b7bf5c1c1f4b69207509c8a7823991f335ad8455'; ShaP[202] := '1c7d4c092961098b79a9b804cbf8ed7088042a30';
  Lista[203] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_3.bundle'; ShaO[203] := 'e26f94d8f7728337f0d8b97d66e0a985eedce176'; ShaP[203] := '37ed5b5ed6af056d19f8f0e1f0bd6d79d9f1b99f';
  Lista[204] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_30.bundle'; ShaO[204] := 'db341fd3d089b4ae960e7144bf1812e6d888fae3'; ShaP[204] := 'b54ff0474b4bc13251972d5eb38bd5143b6a2348';
  Lista[205] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_4.bundle'; ShaO[205] := '45dbc4cb3a1a6ca819a469312de2c7f89e331ef5'; ShaP[205] := '6ff9980c009ca6d4d35ade150409eab0275a09f4';
  Lista[206] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_5.bundle'; ShaO[206] := '7bc4ef2234a3bea3cade444c82f6c6cdad50acee'; ShaP[206] := '0cc5bd0a17fe0ee74b9585536240efca35f2fc31';
  Lista[207] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_6.bundle'; ShaO[207] := 'dcb535769bae1f889ae1c7e379c4dff09b67eca8'; ShaP[207] := 'afa22e659faf20f76e8b7d29ddc214afba2b7892';
  Lista[208] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_7.bundle'; ShaO[208] := 'acbf09035645ba3bb623b7aa99d76a7368b12170'; ShaP[208] := '81b681f02a9c135aa04128eab630ba44963c773b';
  Lista[209] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_8.bundle'; ShaO[209] := '58238c3e0696b8264f799863218151a9f2302cc0'; ShaP[209] := '497de2221db7b43eca76f87d881694b5fca54ba3';
  Lista[210] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_quest_minichallenge_9.bundle'; ShaO[210] := '8fb7efa2b736bfa255dc8d700a95a06fd1b79395'; ShaP[210] := '5b91db9876d12afc779a50c2f1aa491241238168';
  Lista[211] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_trials_testroom.bundle'; ShaO[211] := '37575ff1ecbd6eea8bcd467ab4baeb8c2841a113'; ShaP[211] := 'e991071d79104b869d272abe5614808b27d1964c';
  Lista[212] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_tutorial_level.bundle'; ShaO[212] := '61e3763d0d225679e379ae7924140abc4d99dbf9'; ShaP[212] := '3cefbc6be01f61363c9b81396dd58b15287067c0';
  Lista[213] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_userload.bundle'; ShaO[213] := '676e8f273ba6d503457f1b1fc57744c4c522a5fa'; ShaP[213] := '36573b6ca71246edc35be9ee0d208a2f655d9c62';
  Lista[214] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\scenes_scenes_userswitch.bundle'; ShaO[214] := '2de66c4e20e24a936ab26262f0eea3c88fcd71d9'; ShaP[214] := 'e5a94cfe4cdd522a31c61ba20abc985e9aa6e248';
  Lista[215] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\spriteatlases_assets__uiatlas-gui.bundle'; ShaO[215] := 'fb431bafc2c6dacfe90e68b3d265e2c00660c834'; ShaP[215] := '2385e5b31e65baa053ce15101308590c42cd9e7f';
  Lista[216] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\spriteatlases_assets__uiatlas-titlescreen.bundle'; ShaO[216] := '5fb272629b68aac1d0c503ce100793d0b61b3d25'; ShaP[216] := '10f7c8a6a3f64762f4fc42010cab929c9f661944';
  Lista[217] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\StreamingAssets\aa\StandaloneWindows64\videos-turf4_assets_all.bundle'; ShaO[217] := '5881992622471f6265dff41043ffb42c8bad1a28'; ShaP[217] := '0e4dca2338ae03386e812cc5050673fb2b4e679a';
  Lista[218] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\il2cpp_data\Metadata\global-metadata.dat'; ShaO[218] := 'b397cd934adfebe455ee651d86129a20b3162800'; ShaP[218] := '24944729052531de9df871e15098f76b67a14713';
  Lista[219] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\level0'; ShaO[219] := '61888af37e29bec9ef12353cd56e241cbf994a09'; ShaP[219] := 'b3017848feaa80b4fa0de36c09241475503d8802';
  Lista[220] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\level2'; ShaO[220] := '8bf71b08b869b6e27922f0de9a0284648fef6b0e'; ShaP[220] := '971c919f7a5adef34bd89ce7962904095f8bb5e5';
  Lista[221] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\level3'; ShaO[221] := '7822e11417b13c0e305e3ed5dd0cb94dfebb1bf6'; ShaP[221] := '3117e3f0d08f1a7b7dff27eca556a4d06cf9fb20';
  Lista[222] := 'Demon Turf_Data\Demon Turf\Demon Turf_Data\resources.assets'; ShaO[222] := '40d9098f8b8278148cfb49510aa4065dbd5fbc5c'; ShaP[222] := '9dc52929cc06b074947ce7d49bdb531c6f694a35';
  Lista[223] := 'Demon Turf_Data\level0'; ShaO[223] := '7a908d13645a5524054ab4a732b6d2e83e101e65'; ShaP[223] := '6852465298b636003b1d98166167656aa6053829';
end;

function JogoEm(Dir: String): Boolean;
begin
  Result := FileExists(AddBackslash(Dir) + GAMEEXE) and
            FileExists(AddBackslash(Dir) + PASTA + GAM) and
            DirExists(AddBackslash(Dir) + 'Demon Turf_Data\Demon Turf Tower') and
            DirExists(AddBackslash(Dir) + 'Demon Turf_Data\Demon Turf Neon Splash');
end;

function SteamLibDir(Lib: String): String;
begin
  Result := AddBackslash(Lib) + 'steamapps\common\' + GAMEDIR;
end;

// procura nas bibliotecas da Steam e em caminhos comuns de todas as unidades
function BuscaJogo: String;
var
  Steam, Line, P: String;
  Lines: TArrayOfString;
  I, A, B: Integer;
  L: Char;
begin
  Result := '';
  if not RegQueryStringValue(HKCU, 'Software\Valve\Steam', 'SteamPath', Steam) then
    if not RegQueryStringValue(HKLM, 'SOFTWARE\WOW6432Node\Valve\Steam', 'InstallPath', Steam) then
      Steam := '';
  StringChangeEx(Steam, '/', '\', True);
  if (Steam <> '') and JogoEm(SteamLibDir(Steam)) then begin
    Result := SteamLibDir(Steam); exit;
  end;
  if (Steam <> '') and LoadStringsFromFile(AddBackslash(Steam) + 'steamapps\libraryfolders.vdf', Lines) then
    for I := 0 to GetArrayLength(Lines) - 1 do begin
      Line := Trim(Lines[I]);
      if Pos('"path"', Line) = 1 then begin
        P := Copy(Line, 7, Length(Line));
        A := Pos('"', P);
        if A > 0 then begin
          P := Copy(P, A + 1, Length(P));
          B := Pos('"', P);
          if B > 0 then begin
            P := Copy(P, 1, B - 1);
            StringChangeEx(P, '\\', '\', True);
            if JogoEm(SteamLibDir(P)) then begin
              Result := SteamLibDir(P); exit;
            end;
          end;
        end;
      end;
    end;
  for I := Ord('C') to Ord('Z') do begin
    L := Chr(I);
    if not DirExists(L + ':\') then continue;
    if JogoEm(SteamLibDir(L + ':\Program Files (x86)\Steam')) then Result := SteamLibDir(L + ':\Program Files (x86)\Steam')
    else if JogoEm(SteamLibDir(L + ':\Program Files\Steam')) then Result := SteamLibDir(L + ':\Program Files\Steam')
    else if JogoEm(SteamLibDir(L + ':\SteamLibrary')) then Result := SteamLibDir(L + ':\SteamLibrary')
    else if JogoEm(SteamLibDir(L + ':\Steam')) then Result := SteamLibDir(L + ':\Steam')
    else if JogoEm(SteamLibDir(L + ':\Games\SteamLibrary')) then Result := SteamLibDir(L + ':\Games\SteamLibrary')
    else if JogoEm(SteamLibDir(L + ':\Games\Steam')) then Result := SteamLibDir(L + ':\Games\Steam')
    else if JogoEm(SteamLibDir(L + ':\Jogos\SteamLibrary')) then Result := SteamLibDir(L + ':\Jogos\SteamLibrary')
    else if JogoEm(SteamLibDir(L + ':\Jogos\Steam')) then Result := SteamLibDir(L + ':\Jogos\Steam');
    if Result <> '' then exit;
  end;
end;

function GetGameDir(Param: String): String;
begin
  Result := BuscaJogo;
  if Result = '' then Result := ExpandConstant('{commonpf32}\Steam\steamapps\common\') + GAMEDIR;
end;

procedure AtualizaStatus(Achou: Boolean);
begin
  if Achou then
    StatusLabel.Caption := 'Jogo encontrado automaticamente. Confira o caminho acima e clique em Avançar.'
  else
    StatusLabel.Caption := 'Não encontrei o jogo automaticamente. Clique em Procurar e selecione o "' + GAMEEXE + '".';
end;

procedure BuscaClick(Sender: TObject);
var
  D: String;
begin
  StatusLabel.Caption := 'Procurando...';
  D := BuscaJogo;
  if D <> '' then ExePage.Values[0] := AddBackslash(D) + GAMEEXE;
  AtualizaStatus(D <> '');
end;

procedure FaixaCreditos(Pagina: TNewNotebookPage; Texto: TNewStaticText);
var
  Img: TBitmapImage;
begin
  Img := TBitmapImage.Create(WizardForm);
  Img.Parent := Pagina;
  Img.Stretch := True;
  Img.Left := Texto.Left;
  Img.Width := Texto.Width;
  Img.Height := Img.Width * 120 div 760;
  Img.Top := Pagina.Height - Img.Height - ScaleY(14);
  Img.Bitmap.LoadFromFile(ExpandConstant('{tmp}\creditos.bmp'));
  if Texto.Top + Texto.Height > Img.Top - ScaleY(6) then
    Texto.Height := Img.Top - ScaleY(6) - Texto.Top;
end;

procedure AbreApoio(Sender: TObject);
var
  Err: Integer;
begin
  ShellExecAsOriginalUser('open', 'https://livepix.gg/flash21', '', '', SW_SHOWNORMAL, ewNoWait, Err);
end;

procedure AbreRepo(Sender: TObject);
var
  Err: Integer;
begin
  ShellExecAsOriginalUser('open', 'https://github.com/Flash2021/{#Repo}', '', '', SW_SHOWNORMAL, ewNoWait, Err);
end;

function CriaLink(Y: Integer; Texto: String): TNewStaticText;
begin
  Result := TNewStaticText.Create(WizardForm);
  Result.Parent := WizardForm.FinishedPage;
  Result.Left := WizardForm.FinishedLabel.Left;
  Result.Top := Y;
  Result.Caption := Texto;
  Result.Font.Color := clBlue;
  Result.Font.Style := [fsUnderline];
  Result.Cursor := crHand;
end;

procedure LinksApoio;
var
  Y: Integer;
  L: TNewStaticText;
begin
  { logo acima da faixa de créditos (mesma conta de FaixaCreditos) }
  Y := WizardForm.FinishedPage.Height - (WizardForm.FinishedLabel.Width * 120 div 760) - ScaleY(14) - ScaleY(8) - ScaleY(34);
  L := CriaLink(Y, 'Apoie o tradutor (opcional): livepix.gg/flash21');
  L.OnClick := @AbreApoio;
  L := CriaLink(Y + ScaleY(17), 'Arquivos da tradução no GitHub');
  L.OnClick := @AbreRepo;
  if WizardForm.FinishedLabel.Top + WizardForm.FinishedLabel.Height > Y - ScaleY(6) then
    WizardForm.FinishedLabel.Height := Y - ScaleY(6) - WizardForm.FinishedLabel.Top;
end;

procedure InitializeWizard;
var
  D: String;
  Btn: TNewButton;
begin
  ExtractTemporaryFile('creditos.bmp');
  FaixaCreditos(WizardForm.WelcomePage, WizardForm.WelcomeLabel2);
  FaixaCreditos(WizardForm.FinishedPage, WizardForm.FinishedLabel);
  LinksApoio;
  WizardForm.BeveledLabel.Font.Color := $8C3A22;
  WizardForm.BeveledLabel.Font.Style := [fsBold];
  ExePage := CreateInputFilePage(wpWelcome, 'Localizar o jogo',
    'Selecione o executável de Demon Turf.',
    'Selecione o arquivo "' + GAMEEXE + '" que fica na pasta do jogo.' + #13#10 +
    'Na Steam: clique com o botão direito no jogo > Gerenciar > Ver arquivos locais.');
  ExePage.Add('Executável do jogo:', 'Demon Turf|' + GAMEEXE + '|Executáveis (*.exe)|*.exe', '.exe');
  Btn := TNewButton.Create(ExePage);
  Btn.Parent := ExePage.Surface;
  Btn.Caption := 'Busca automática';
  Btn.Width := ScaleX(140);
  Btn.Height := WizardForm.NextButton.Height;
  Btn.Top := ExePage.Edits[0].Top + ExePage.Edits[0].Height + ScaleY(12);
  Btn.Left := 0;
  Btn.OnClick := @BuscaClick;
  StatusLabel := TNewStaticText.Create(ExePage);
  StatusLabel.Parent := ExePage.Surface;
  StatusLabel.Top := Btn.Top + Btn.Height + ScaleY(10);
  StatusLabel.Left := 0;
  StatusLabel.Width := ExePage.SurfaceWidth;
  StatusLabel.AutoSize := False;
  StatusLabel.WordWrap := True;
  StatusLabel.Height := ScaleY(40);
  D := WizardForm.DirEdit.Text;          // /DIR= da linha de comando, ou o padrão (busca automática)
  if not JogoEm(D) then D := BuscaJogo;
  if D <> '' then ExePage.Values[0] := AddBackslash(D) + GAMEEXE;
  AtualizaStatus(D <> '');
end;

function NextButtonClick(CurPageID: Integer): Boolean;
var
  Exe: String;
begin
  Result := True;
  if CurPageID = ExePage.ID then begin
    Exe := Trim(ExePage.Values[0]);
    if (Exe = '') or not FileExists(Exe) then begin
      MsgBox('Selecione o arquivo "' + GAMEEXE + '".', mbError, MB_OK);
      Result := False;
    end else if CompareText(ExtractFileName(Exe), GAMEEXE) <> 0 then begin
      MsgBox('O arquivo escolhido não é o "' + GAMEEXE + '".' + #13#10 +
             'Selecione o executável que fica na pasta do jogo.', mbError, MB_OK);
      Result := False;
    end else if not JogoEm(ExtractFileDir(Exe)) then begin
      MsgBox('Não encontrei os três jogos (Demon Turf, Neon Splash e Tower) dentro da pasta Demon Turf_Data do executável escolhido.', mbError, MB_OK);
      Result := False;
    end else
      WizardForm.DirEdit.Text := ExtractFileDir(Exe);
  end;
end;

function Sha(F: String): String;
begin
  Result := '?';
  try
    if FileExists(F) then Result := Lowercase(GetSHA1OfFile(F));
  except
    Result := '?';
  end;
end;

function PodeGravar(F: String): Boolean;
var
  D: TFileStream;
begin
  Result := False;
  try
    D := TFileStream.Create(F, fmOpenReadWrite or fmShareExclusive);
    D.Free;
    Result := True;
  except
    Log('PodeGravar: ' + F + ': ' + GetExceptionMessage);
  end;
end;

function JogoFechado(G: String): Boolean;
var
  I: Integer;
begin
  InitLista;
  Result := PodeGravar(G + GAMEEXE);
  for I := 0 to GetArrayLength(Lista) - 1 do
    if Result then Result := PodeGravar(G + PASTA + Lista[I]);
end;

// guarda o original; aceita: arquivo original, ou tradução já instalada com o original guardado
function Guarda1(G, N, ShaOrig, ShaPT: String): Boolean;
var
  S: String;
begin
  S := Sha(G + PASTA + N);
  if S = ShaOrig then
    Result := (Sha(G + GUARDA + N) = ShaOrig) or
              (ForceDirectories(ExtractFileDir(G + GUARDA + N)) and CopyFile(G + PASTA + N, G + GUARDA + N, False) and (Sha(G + GUARDA + N) = ShaOrig))
  else
    Result := (Sha(G + GUARDA + N) = ShaOrig) and ((S = ShaPT) or (S = GetIniString('sha1', N, '-', G + MARCA)));
end;

// só devolve por cima de arquivo que é da tradução; um arquivo trocado por atualização da Steam fica como está
function Devolve1(G, N, ShaOrig, ShaPT: String; Sempre: Boolean): Boolean;
var
  S: String;
begin
  Result := True;
  S := Sha(G + PASTA + N);
  if S = ShaOrig then exit;
  if Sempre or (S = ShaPT) or (S = GetIniString('sha1', N, '-', G + MARCA)) then
    Result := (Sha(G + GUARDA + N) = ShaOrig) and CopyFile(G + GUARDA + N, G + PASTA + N, False) and (Sha(G + PASTA + N) = ShaOrig);
end;

function DevolveTudo(G: String; Sempre: Boolean): Boolean;
var
  I: Integer;
begin
  InitLista;
  Result := True;
  for I := 0 to GetArrayLength(Lista) - 1 do
    Result := Devolve1(G, Lista[I], ShaO[I], ShaP[I], Sempre) and Result;
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  G, Ruim: String;
  I: Integer;
begin
  Result := '';
  G := AddBackslash(WizardDirValue);
  if not JogoFechado(G) then begin
    Result := 'Não consegui abrir os arquivos do jogo para gravar. Feche o jogo e tente de novo. Nada foi alterado.';
    exit;
  end;
  Ruim := '';
  InitLista;
  for I := 0 to GetArrayLength(Lista) - 1 do
    if (Ruim = '') and not Guarda1(G, Lista[I], ShaO[I], ShaP[I]) then Ruim := Lista[I];
  if Ruim <> '' then begin
    if not FileExists(G + MARCA) then DelTree(G + 'PTBR_Traducao', True, True, True);
    Result := 'O arquivo "' + ExtractFileName(Ruim) + '" não é da versão para a qual a tradução foi feita' +
              ' (o jogo pode ter sido atualizado ou ter outra modificação), ou falta espaço em disco.' + #13#10#13#10 +
              'Nada foi alterado. Na Steam, use "Verificar integridade dos arquivos" e execute o instalador de novo.' +
              ' Se o erro continuar, o jogo foi atualizado e a tradução precisa ser ajustada.';
    exit;
  end;
  Mexeu := True;
end;

procedure CurStepChanged(CurStep: TSetupStep);
var
  G: String;
  I: Integer;
  Ok: Boolean;
begin
  if CurStep <> ssPostInstall then exit;
  G := ExpandConstant('{app}\');
  InitLista;
  Ok := True;
  for I := 0 to GetArrayLength(Lista) - 1 do
    if Ok then Ok := Sha(G + PASTA + Lista[I]) = ShaP[I];
  if not Ok then begin
    DevolveTudo(G, True);
    SuppressibleMsgBox('A tradução não foi gravada corretamente, e os arquivos do jogo voltaram ao original. Execute o instalador de novo.', mbError, MB_OK, IDOK);
    exit;
  end;
  for I := 0 to GetArrayLength(Lista) - 1 do
    SetIniString('sha1', Lista[I], ShaP[I], G + MARCA);
  Pronto := True;
end;

// a caixa do LEIAME cobria a faixa de créditos
procedure CurPageChanged(CurPageID: Integer);
begin
  if CurPageID = wpFinished then WizardForm.RunList.Height := ScaleY(24);
end;

// instalação cancelada ou interrompida no meio: volta ao original (se já havia tradução instalada, ela fica)
procedure DeinitializeSetup;
var
  G: String;
begin
  if not Mexeu or Pronto then exit;
  G := AddBackslash(WizardDirValue);
  if not FileExists(G + MARCA) then DevolveTudo(G, True);
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  G: String;
begin
  if CurUninstallStep <> usUninstall then exit;
  G := ExpandConstant('{app}\');
  while not (JogoFechado(G) and DevolveTudo(G, False)) do
    if SuppressibleMsgBox('Não foi possível restaurar os arquivos do jogo (talvez ele esteja aberto).' + #13#10#13#10 +
              'Feche o jogo e clique em OK para tentar de novo.', mbError, MB_OKCANCEL, IDCANCEL) <> IDOK then Abort;
end;
