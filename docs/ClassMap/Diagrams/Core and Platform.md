---
title: Core and Platform diagrams
tags: [class-map, mermaid]
---

# Core and Platform: class diagrams

Mermaid class diagrams for the Core and Platform subsystem, one per section, with each header file that holds several classes drawn as a namespace. Grey boxes are classes from outside the diagram. `<|--` is inheritance, `*--` ownership (by value, `Zdis<>` or a list), `o--` a pointer. [[Canvases/Core and Platform|Open the canvas]] · [[Home|Subsystem map]]

## Abstractions
18 classes from GLWindow.h, GameEngine.h, HUD.h, HUDOverlay.h, Panes.h, Postprocessing.h.

```mermaid
classDiagram
  direction LR
  namespace file_GLWindow_h {
    class GLWindow
    class GLWindowChildren
    class GLWindowManager
    class GLWindowManagerTimer
    class GLWindowStack
    class gl2D
  }
  class GameEngine
  namespace file_HUD_h {
    class GUILockButton
    class HUD
    class OptionsToggle
  }
  namespace file_HUDOverlay_h {
    class HUDObject
    class HUDObjects
    class HUDOverlayManager
  }
  namespace file_Panes_h {
    class Panes4
    class PanesH
    class PanesV
  }
  namespace file_Postprocessing_h {
    class Postprocessing
    class Postprocessor
  }
  class Audio
  style Audio fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Display
  style Display fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColorDepth
  style FBOColorDepth fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class HRTimer
  style HRTimer fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Interface
  style Interface fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Material
  style Material fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Proce55Viewer2d
  style Proce55Viewer2d fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_CoolButton
  style fx_CoolButton fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class fx_CoolButtonToggle
  style fx_CoolButtonToggle fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<LinkedList>> GLWindowChildren
  <<LinkedList>> GLWindowManager
  <<ListItem>> GLWindowManagerTimer
  <<LinkedList>> GLWindowStack
  <<ListItem>> HUDObject
  <<LinkedList>> HUDObjects
  <<LinkedList>> Postprocessing
  <<ListItem>> Postprocessor
  GLWindow *-- FBOColorDepth
  GLWindow *-- GLWindowChildren
  GLWindow <|-- GameEngine
  GLWindow <|-- Panes4
  GLWindow <|-- PanesH
  GLWindow <|-- PanesV
  GLWindow o-- Display
  GLWindow o-- GLWindowManager
  GLWindow o-- Interface
  GLWindowManager o-- Display
  GLWindowManager o-- GLWindow
  GLWindowManager o-- Interface
  GLWindowManagerTimer o-- GLWindowManager
  GUILockButton o-- HUDOverlayManager
  GameEngine o-- Audio
  HRTimer <|-- GLWindowManagerTimer
  HUD o-- GUILockButton
  HUD o-- HUDObject
  HUD o-- OptionsToggle
  HUDObject o-- GLWindow
  HUDOverlayManager *-- HUDObjects
  HUDOverlayManager <|-- HUD
  Panes4 o-- GLWindow
  PanesH o-- GLWindow
  PanesV o-- GLWindow
  Postprocessing "1" *-- "many" Postprocessor : list
  Postprocessor *-- Material
  Postprocessor o-- Display
  Proce55Viewer2d <|-- HUDOverlayManager
  fx_CoolButton <|-- OptionsToggle
  fx_CoolButtonToggle <|-- GUILockButton
```

## Application
2 classes from AppFramework.h, Application.h.

```mermaid
classDiagram
  direction LR
  class WindowsAppFramework
  class Application
```

## Framework root (part 1 of 3)
46 classes from Hardware.h.

```mermaid
classDiagram
  direction LR
  namespace file_Hardware_h {
    class Hardware
    class HardwareSettings
    class Joystick
    class JoystickAxes
    class JoystickAxis
    class JoystickAxisHandle
    class JoystickAxisHandles
    class JoystickButton
    class JoystickButtonHandle
    class JoystickButtonHandles
    class JoystickButtons
    class JoystickHandle
    class JoystickHandles
    class Joysticks
    class Keyboard
    class KeyboardHandle
    class KeyboardHandles
    class Keyboards
    class Mice
    class Monitor
    class MonitorHandle
    class MonitorHandles
    class Monitors
    class Mouse
    class MouseCursor
    class MouseCursorHandle
    class MouseCursorHandles
    class MouseCursors
    class MouseHandle
    class MouseHandles
    class VideoMode
    class VideoModeHandle
    class VideoModeHandles
    class VideoModes
    class Window
    class WindowEvent
    class WindowEventHandle
    class WindowEventHandles
    class WindowEvents
    class WindowHandle
    class WindowHandles
    class WindowSettings
    class WindowSettingsHandle
    class WindowSettingsHandles
    class WindowSettingses
    class Windows
  }
  class ZIndexed
  style ZIndexed fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> Joystick
  <<LinkedList>> JoystickAxes
  <<ListItem>> JoystickAxis
  <<Handle>> JoystickAxisHandle
  <<LinkedList>> JoystickAxisHandles
  <<ListItem>> JoystickButton
  <<Handle>> JoystickButtonHandle
  <<LinkedList>> JoystickButtonHandles
  <<LinkedList>> JoystickButtons
  <<Handle>> JoystickHandle
  <<LinkedList>> JoystickHandles
  <<LinkedList>> Joysticks
  <<ListItem>> Keyboard
  <<Handle>> KeyboardHandle
  <<LinkedList>> KeyboardHandles
  <<LinkedList>> Keyboards
  <<LinkedList>> Mice
  <<ListItem>> Monitor
  <<Handle>> MonitorHandle
  <<LinkedList>> MonitorHandles
  <<LinkedList>> Monitors
  <<ListItem>> Mouse
  <<ListItem>> MouseCursor
  <<Handle>> MouseCursorHandle
  <<LinkedList>> MouseCursorHandles
  <<LinkedList>> MouseCursors
  <<Handle>> MouseHandle
  <<LinkedList>> MouseHandles
  <<ListItem>> VideoMode
  <<Handle>> VideoModeHandle
  <<LinkedList>> VideoModeHandles
  <<LinkedList>> VideoModes
  <<ListItem>> Window
  <<ListItem>> WindowEvent
  <<Handle>> WindowEventHandle
  <<LinkedList>> WindowEventHandles
  <<LinkedList>> WindowEvents
  <<Handle>> WindowHandle
  <<LinkedList>> WindowHandles
  <<ListItem>> WindowSettings
  <<Handle>> WindowSettingsHandle
  <<LinkedList>> WindowSettingsHandles
  <<LinkedList>> WindowSettingses
  <<LinkedList>> Windows
  Hardware *-- HardwareSettings
  Hardware *-- Joysticks
  Hardware *-- Monitors
  Hardware *-- Windows
  Joystick *-- JoystickAxes
  Joystick *-- JoystickButtons
  JoystickAxes "1" *-- "many" JoystickAxis : list
  JoystickAxisHandle o-- JoystickAxis
  JoystickAxisHandles "1" *-- "many" JoystickAxisHandle : list
  JoystickButtonHandle o-- JoystickButton
  JoystickButtonHandles "1" *-- "many" JoystickButtonHandle : list
  JoystickButtons "1" *-- "many" JoystickButton : list
  JoystickHandle o-- Joystick
  JoystickHandles "1" *-- "many" JoystickHandle : list
  Joysticks "1" *-- "many" Joystick : list
  Joysticks *-- ZIndexed
  KeyboardHandle o-- Keyboard
  KeyboardHandles "1" *-- "many" KeyboardHandle : list
  Keyboards "1" *-- "many" Keyboard : list
  Mice "1" *-- "many" Mouse : list
  Monitor *-- VideoModes
  Monitor *-- ZIndexed
  MonitorHandle o-- Monitor
  MonitorHandles "1" *-- "many" MonitorHandle : list
  Monitors "1" *-- "many" Monitor : list
  Mouse *-- MouseCursors
  MouseCursorHandle o-- MouseCursor
  MouseCursorHandles "1" *-- "many" MouseCursorHandle : list
  MouseCursors "1" *-- "many" MouseCursor : list
  MouseHandle o-- Mouse
  MouseHandles "1" *-- "many" MouseHandle : list
  VideoModeHandle o-- VideoMode
  VideoModeHandles "1" *-- "many" VideoModeHandle : list
  VideoModes "1" *-- "many" VideoMode : list
  Window *-- Keyboard
  Window *-- Mouse
  Window *-- WindowSettings
  WindowEventHandle o-- WindowEvent
  WindowEventHandles "1" *-- "many" WindowEventHandle : list
  WindowEvents "1" *-- "many" WindowEvent : list
  WindowHandle o-- Window
  WindowHandles "1" *-- "many" WindowHandle : list
  WindowSettings o-- HardwareSettings
  WindowSettingsHandle o-- WindowSettings
  WindowSettingsHandles "1" *-- "many" WindowSettingsHandle : list
  WindowSettingses "1" *-- "many" WindowSettings : list
  Windows "1" *-- "many" Window : list
```

## Framework root (part 2 of 3)
70 classes from Steamworks.h.

```mermaid
classDiagram
  direction LR
  namespace file_Steamworks_h {
    class SteamAchievement
    class SteamAchievementDefinition
    class SteamAchievementDefinitionHandle
    class SteamAchievementDefinitionHandles
    class SteamAchievementDefinitions
    class SteamAchievementHandle
    class SteamAchievementHandles
    class SteamAchievements
    class SteamClientBeginAuthentication_t
    class SteamClientInitiateConnection_t
    class SteamClientLeavingServer_t
    class SteamClientSendLocalUpdate_t
    class SteamFavoriteGame
    class SteamFavoriteGameHandle
    class SteamFavoriteGameHandles
    class SteamFavoriteGames
    class SteamGame
    class SteamGameHandle
    class SteamGameHandles
    class SteamGames
    class SteamLeaderboard
    class SteamLeaderboardHandle
    class SteamLeaderboardHandles
    class SteamLeaderboards
    class SteamLobbies
    class SteamLobby
    class SteamLobbyChat
    class SteamLobbyChatHandle
    class SteamLobbyChatHandles
    class SteamLobbyChats
    class SteamLobbyHandle
    class SteamLobbyHandles
    class SteamLobbySearchCriteria
    class SteamLobbySearchCriteriaHandle
    class SteamLobbySearchCriteriaHandles
    class SteamLobbySearchCriterias
    class SteamNode
    class SteamNodeHandle
    class SteamNodeHandles
    class SteamNodes
    class SteamProfile
    class SteamProfileHandle
    class SteamProfileHandles
    class SteamProfiles
    class SteamServerExiting_t
    class SteamServerFailAuthentication_t
    class SteamServerListResponse
    class SteamServerPassAuthentication_t
    class SteamServerPingResponse
    class SteamServerPingResponse_t
    class SteamServerPlayer
    class SteamServerPlayerHandle
    class SteamServerPlayerHandles
    class SteamServerPlayers
    class SteamServerPlayersResponse
    class SteamServerRulesResponse
    class SteamServerSendInfo_t
    class SteamServerUpdateWorld_t
    class SteamService
    class SteamServiceHandle
    class SteamServiceHandles
    class SteamServices
    class SteamStat
    class SteamStatDefinition
    class SteamStatDefinitionHandle
    class SteamStatDefinitionHandles
    class SteamStatDefinitions
    class SteamStatHandle
    class SteamStatHandles
    class SteamStats
  }
  <<ListItem>> SteamAchievement
  <<ListItem>> SteamAchievementDefinition
  <<Handle>> SteamAchievementDefinitionHandle
  <<LinkedList>> SteamAchievementDefinitionHandles
  <<LinkedList>> SteamAchievementDefinitions
  <<Handle>> SteamAchievementHandle
  <<LinkedList>> SteamAchievementHandles
  <<LinkedList>> SteamAchievements
  <<ListItem>> SteamFavoriteGame
  <<Handle>> SteamFavoriteGameHandle
  <<LinkedList>> SteamFavoriteGameHandles
  <<LinkedList>> SteamFavoriteGames
  <<ListItem>> SteamGame
  <<Handle>> SteamGameHandle
  <<LinkedList>> SteamGameHandles
  <<LinkedList>> SteamGames
  <<ListItem>> SteamLeaderboard
  <<Handle>> SteamLeaderboardHandle
  <<LinkedList>> SteamLeaderboardHandles
  <<LinkedList>> SteamLeaderboards
  <<LinkedList>> SteamLobbies
  <<ListItem>> SteamLobby
  <<ListItem>> SteamLobbyChat
  <<Handle>> SteamLobbyChatHandle
  <<LinkedList>> SteamLobbyChatHandles
  <<LinkedList>> SteamLobbyChats
  <<Handle>> SteamLobbyHandle
  <<LinkedList>> SteamLobbyHandles
  <<ListItem>> SteamLobbySearchCriteria
  <<Handle>> SteamLobbySearchCriteriaHandle
  <<LinkedList>> SteamLobbySearchCriteriaHandles
  <<LinkedList>> SteamLobbySearchCriterias
  <<ListItem>> SteamNode
  <<Handle>> SteamNodeHandle
  <<LinkedList>> SteamNodeHandles
  <<LinkedList>> SteamNodes
  <<ListItem>> SteamProfile
  <<Handle>> SteamProfileHandle
  <<LinkedList>> SteamProfileHandles
  <<LinkedList>> SteamProfiles
  <<ListItem>> SteamServerPlayer
  <<Handle>> SteamServerPlayerHandle
  <<LinkedList>> SteamServerPlayerHandles
  <<LinkedList>> SteamServerPlayers
  <<ListItem>> SteamService
  <<Handle>> SteamServiceHandle
  <<LinkedList>> SteamServiceHandles
  <<LinkedList>> SteamServices
  <<ListItem>> SteamStat
  <<ListItem>> SteamStatDefinition
  <<Handle>> SteamStatDefinitionHandle
  <<LinkedList>> SteamStatDefinitionHandles
  <<LinkedList>> SteamStatDefinitions
  <<Handle>> SteamStatHandle
  <<LinkedList>> SteamStatHandles
  <<LinkedList>> SteamStats
  SteamAchievementDefinitionHandle o-- SteamAchievementDefinition
  SteamAchievementDefinitionHandles "1" *-- "many" SteamAchievementDefinitionHandle : list
  SteamAchievementDefinitions "1" *-- "many" SteamAchievementDefinition : list
  SteamAchievementHandle o-- SteamAchievement
  SteamAchievementHandles "1" *-- "many" SteamAchievementHandle : list
  SteamAchievements "1" *-- "many" SteamAchievement : list
  SteamFavoriteGameHandle o-- SteamFavoriteGame
  SteamFavoriteGameHandles "1" *-- "many" SteamFavoriteGameHandle : list
  SteamFavoriteGames "1" *-- "many" SteamFavoriteGame : list
  SteamGameHandle o-- SteamGame
  SteamGameHandles "1" *-- "many" SteamGameHandle : list
  SteamGames "1" *-- "many" SteamGame : list
  SteamLeaderboardHandle o-- SteamLeaderboard
  SteamLeaderboardHandles "1" *-- "many" SteamLeaderboardHandle : list
  SteamLeaderboards "1" *-- "many" SteamLeaderboard : list
  SteamLobbies "1" *-- "many" SteamLobby : list
  SteamLobby *-- SteamLobbyChats
  SteamLobby *-- SteamProfiles
  SteamLobbyChatHandle o-- SteamLobbyChat
  SteamLobbyChatHandles "1" *-- "many" SteamLobbyChatHandle : list
  SteamLobbyChats "1" *-- "many" SteamLobbyChat : list
  SteamLobbyHandle o-- SteamLobby
  SteamLobbyHandles "1" *-- "many" SteamLobbyHandle : list
  SteamLobbySearchCriteriaHandle o-- SteamLobbySearchCriteria
  SteamLobbySearchCriteriaHandles "1" *-- "many" SteamLobbySearchCriteriaHandle : list
  SteamLobbySearchCriterias "1" *-- "many" SteamLobbySearchCriteria : list
  SteamNode <|-- SteamLeaderboard
  SteamNode <|-- SteamLobby
  SteamNodeHandle o-- SteamNode
  SteamNodeHandles "1" *-- "many" SteamNodeHandle : list
  SteamNodes "1" *-- "many" SteamNode : list
  SteamProfileHandle o-- SteamProfile
  SteamProfileHandles "1" *-- "many" SteamProfileHandle : list
  SteamProfiles "1" *-- "many" SteamProfile : list
  SteamServerListResponse o-- SteamServices
  SteamServerPingResponse o-- SteamService
  SteamServerPlayerHandle o-- SteamServerPlayer
  SteamServerPlayerHandles "1" *-- "many" SteamServerPlayerHandle : list
  SteamServerPlayers "1" *-- "many" SteamServerPlayer : list
  SteamServerPlayersResponse o-- SteamService
  SteamServerRulesResponse o-- SteamService
  SteamService *-- SteamServerPingResponse
  SteamService *-- SteamServerPlayers
  SteamService *-- SteamServerPlayersResponse
  SteamService *-- SteamServerRulesResponse
  SteamServiceHandle o-- SteamService
  SteamServiceHandles "1" *-- "many" SteamServiceHandle : list
  SteamServices "1" *-- "many" SteamService : list
  SteamStatDefinitionHandle o-- SteamStatDefinition
  SteamStatDefinitionHandles "1" *-- "many" SteamStatDefinitionHandle : list
  SteamStatDefinitions "1" *-- "many" SteamStatDefinition : list
  SteamStatHandle o-- SteamStat
  SteamStatHandles "1" *-- "many" SteamStatHandle : list
  SteamStats "1" *-- "many" SteamStat : list
```

## Framework root (part 3 of 3)
40 classes from Steamworks.h, waveout.h.

```mermaid
classDiagram
  direction LR
  namespace file_Steamworks_h {
    class SteamChatRoom
    class SteamChatRoomHandle
    class SteamChatRoomHandles
    class SteamChatRooms
    class SteamClientPing_t
    class SteamDLC
    class SteamDLCDefinition
    class SteamDLCDefinitionHandle
    class SteamDLCDefinitionHandles
    class SteamDLCDefinitions
    class SteamDLCHandle
    class SteamDLCHandles
    class SteamDLCs
    class SteamP2P
    class SteamP2PHandle
    class SteamP2PHandles
    class SteamP2PSendingTicket_t
    class SteamP2Ps
    class SteamRequest
    class SteamRequestCallback
    class SteamRequestHandle
    class SteamRequestHandles
    class SteamRequests
    class SteamStorage
    class SteamStorageHandle
    class SteamStorageHandles
    class SteamStorages
    class SteamVoice
    class SteamVoiceChatData_t
    class SteamVoiceChatPing_t
    class SteamVoiceHandle
    class SteamVoiceHandles
    class SteamVoices
    class SteamWorks
    class SteamWorkshopItem
    class SteamWorkshopItemHandle
    class SteamWorkshopItemHandles
    class SteamWorkshopItems
  }
  namespace file_waveout_h {
    class AudioProvider
    class WaveOut
  }
  class SteamAchievement
  style SteamAchievement fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamAchievements
  style SteamAchievements fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamFavoriteGames
  style SteamFavoriteGames fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamGame
  style SteamGame fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamGames
  style SteamGames fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamLeaderboard
  style SteamLeaderboard fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamLeaderboards
  style SteamLeaderboards fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamLobbies
  style SteamLobbies fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamLobby
  style SteamLobby fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamLobbySearchCriterias
  style SteamLobbySearchCriterias fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamNode
  style SteamNode fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamProfile
  style SteamProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamProfiles
  style SteamProfiles fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamService
  style SteamService fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamServices
  style SteamServices fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamStat
  style SteamStat fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class SteamStats
  style SteamStats fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> SteamChatRoom
  <<Handle>> SteamChatRoomHandle
  <<LinkedList>> SteamChatRoomHandles
  <<LinkedList>> SteamChatRooms
  <<ListItem>> SteamDLC
  <<ListItem>> SteamDLCDefinition
  <<Handle>> SteamDLCDefinitionHandle
  <<LinkedList>> SteamDLCDefinitionHandles
  <<LinkedList>> SteamDLCDefinitions
  <<Handle>> SteamDLCHandle
  <<LinkedList>> SteamDLCHandles
  <<LinkedList>> SteamDLCs
  <<ListItem>> SteamP2P
  <<Handle>> SteamP2PHandle
  <<LinkedList>> SteamP2PHandles
  <<LinkedList>> SteamP2Ps
  <<ListItem>> SteamRequest
  <<Handle>> SteamRequestHandle
  <<LinkedList>> SteamRequestHandles
  <<LinkedList>> SteamRequests
  <<ListItem>> SteamStorage
  <<Handle>> SteamStorageHandle
  <<LinkedList>> SteamStorageHandles
  <<LinkedList>> SteamStorages
  <<ListItem>> SteamVoice
  <<Handle>> SteamVoiceHandle
  <<LinkedList>> SteamVoiceHandles
  <<LinkedList>> SteamVoices
  <<ListItem>> SteamWorkshopItem
  <<Handle>> SteamWorkshopItemHandle
  <<LinkedList>> SteamWorkshopItemHandles
  <<LinkedList>> SteamWorkshopItems
  SteamChatRoomHandle o-- SteamChatRoom
  SteamChatRoomHandles "1" *-- "many" SteamChatRoomHandle : list
  SteamChatRooms "1" *-- "many" SteamChatRoom : list
  SteamDLCDefinitionHandle o-- SteamDLCDefinition
  SteamDLCDefinitionHandles "1" *-- "many" SteamDLCDefinitionHandle : list
  SteamDLCDefinitions "1" *-- "many" SteamDLCDefinition : list
  SteamDLCHandle o-- SteamDLC
  SteamDLCHandles "1" *-- "many" SteamDLCHandle : list
  SteamDLCs "1" *-- "many" SteamDLC : list
  SteamNode <|-- SteamChatRoom
  SteamNode <|-- SteamDLC
  SteamNode <|-- SteamDLCDefinition
  SteamNode <|-- SteamP2P
  SteamNode <|-- SteamStorage
  SteamNode <|-- SteamVoice
  SteamNode <|-- SteamWorkshopItem
  SteamP2PHandle o-- SteamP2P
  SteamP2PHandles "1" *-- "many" SteamP2PHandle : list
  SteamP2Ps "1" *-- "many" SteamP2P : list
  SteamRequest *-- SteamRequestCallback
  SteamRequestCallback o-- SteamAchievement
  SteamRequestCallback o-- SteamAchievements
  SteamRequestCallback o-- SteamChatRoom
  SteamRequestCallback o-- SteamChatRooms
  SteamRequestCallback o-- SteamDLC
  SteamRequestCallback o-- SteamDLCs
  SteamRequestCallback o-- SteamGame
  SteamRequestCallback o-- SteamGames
  SteamRequestCallback o-- SteamLeaderboard
  SteamRequestCallback o-- SteamLeaderboards
  SteamRequestCallback o-- SteamLobbies
  SteamRequestCallback o-- SteamLobby
  SteamRequestCallback o-- SteamP2P
  SteamRequestCallback o-- SteamP2Ps
  SteamRequestCallback o-- SteamProfile
  SteamRequestCallback o-- SteamProfiles
  SteamRequestCallback o-- SteamService
  SteamRequestCallback o-- SteamServices
  SteamRequestCallback o-- SteamStat
  SteamRequestCallback o-- SteamStats
  SteamRequestCallback o-- SteamStorage
  SteamRequestCallback o-- SteamStorages
  SteamRequestCallback o-- SteamVoice
  SteamRequestCallback o-- SteamVoices
  SteamRequestCallback o-- SteamWorkshopItem
  SteamRequestCallback o-- SteamWorkshopItems
  SteamRequestHandle o-- SteamRequest
  SteamRequestHandles "1" *-- "many" SteamRequestHandle : list
  SteamRequests "1" *-- "many" SteamRequest : list
  SteamStorageHandle o-- SteamStorage
  SteamStorageHandles "1" *-- "many" SteamStorageHandle : list
  SteamStorages "1" *-- "many" SteamStorage : list
  SteamVoiceHandle o-- SteamVoice
  SteamVoiceHandles "1" *-- "many" SteamVoiceHandle : list
  SteamVoices "1" *-- "many" SteamVoice : list
  SteamWorks *-- SteamAchievements
  SteamWorks *-- SteamChatRooms
  SteamWorks *-- SteamFavoriteGames
  SteamWorks *-- SteamLeaderboards
  SteamWorks *-- SteamLobbies
  SteamWorks *-- SteamLobbySearchCriterias
  SteamWorks *-- SteamP2Ps
  SteamWorks *-- SteamProfile
  SteamWorks *-- SteamRequests
  SteamWorks *-- SteamService
  SteamWorks *-- SteamStats
  SteamWorks *-- SteamStorages
  SteamWorks *-- SteamVoices
  SteamWorkshopItemHandle o-- SteamWorkshopItem
  SteamWorkshopItemHandles "1" *-- "many" SteamWorkshopItemHandle : list
  SteamWorkshopItems "1" *-- "many" SteamWorkshopItem : list
  WaveOut o-- AudioProvider
```

## Randomness
6 classes from IncrementalHalton.h, Randoms.h.

```mermaid
classDiagram
  direction LR
  class cHaltonSequence3
  namespace file_Randoms_h {
    class MT19937intRand
    class Random
    class Randoms
    class Ziggurat
    class randSet
  }
  <<ListItem>> Random
  <<LinkedList>> Randoms
  Random *-- MT19937intRand
  Randoms "1" *-- "many" Random : list
  Randoms *-- Ziggurat
```

## System
22 classes from CDateTime.h, CTimer.h, CommandLine.h, Derar.h, GetTotalMemory.h, HRTimer.h, LoadingSequence.h, TSCTime.h, WebAPI.h, WebPage.h, pThread.h.

```mermaid
classDiagram
  direction LR
  namespace file_CDateTime_h {
    class CDate
    class CDateTime
    class CTime
  }
  class CTimer
  class CCommandLine
  class Derar
  class GetTotalMemory
  namespace file_HRTimer_h {
    class HRTimer
    class Timers
  }
  namespace file_LoadingSequence_h {
    class LoadingSequence
    class LoadingSequenceThread
    class ThreadedLoadingSequence
  }
  class TSCTime
  class AuthRequest
  namespace file_WebPage_h {
    class DelayedWebFormRequest
    class MemoryStruct
    class RemoteFileHTTP
    class WebForm
    class WebFormElement
    class WebPage
  }
  namespace file_pThread_h {
    class pThread
    class pThreads
  }
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> AuthRequest
  <<ListItem>> HRTimer
  <<ListItem>> LoadingSequenceThread
  <<LinkedList>> Timers
  <<LinkedList>> WebForm
  <<ListItem>> WebFormElement
  <<ListItem>> WebPage
  <<ListItem>> pThread
  <<LinkedList>> pThreads
  CDateTime *-- CDate
  CDateTime *-- CTime
  DelayedWebFormRequest *-- WebForm
  GLWindow <|-- LoadingSequence
  GLWindow <|-- ThreadedLoadingSequence
  WebPage *-- MemoryStruct
  WebPage <|-- AuthRequest
  pThread <|-- LoadingSequenceThread
  pThread <|-- WebPage
```

## Time
10 classes from Delay.h, Stopwatch.h, Tween.h, Tweens.h.

```mermaid
classDiagram
  direction LR
  namespace file_Delay_h {
    class Delay
    class DelayString
    class DelayStringHandle
    class DelayStringHandles
    class DelayStrings
  }
  namespace file_Stopwatch_h {
    class Stopwatch
    class Stopwatches
  }
  class Tween
  namespace file_Tweens_h {
    class TweenToTexture
    class Tweens
  }
  class DisplayList
  style DisplayList fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ProceduralImage
  style ProceduralImage fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> DelayString
  <<Handle>> DelayStringHandle
  <<LinkedList>> DelayStringHandles
  <<LinkedList>> DelayStrings
  <<ListItem>> Stopwatch
  <<LinkedList>> Stopwatches
  <<ListItem>> Tween
  <<ListItem>> TweenToTexture
  <<LinkedList>> Tweens
  DelayString *-- Delay
  DelayStringHandle o-- DelayString
  DelayStringHandles "1" *-- "many" DelayStringHandle : list
  DelayStrings "1" *-- "many" DelayString : list
  ProceduralImage <|-- TweenToTexture
  Tween *-- DisplayList
```

## Tools
2 classes from ShaderLab.h, TwoDeeElementEditor.h.

```mermaid
classDiagram
  direction LR
  class ShaderLab
  class TwoDeeElementEditor
  class ASCIIProfile
  style ASCIIProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class Cartesiands
  style Cartesiands fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ElectroCloudsProfile
  style ElectroCloudsProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class ElectronCloudsProfile
  style ElectronCloudsProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class EmissionCloudsProfile
  style EmissionCloudsProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class FBOColor
  style FBOColor fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class GLWindow
  style GLWindow fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class OldTVProfile
  style OldTVProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TwoDeeStroke
  style TwoDeeStroke fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TwoDeeStrokeCollection
  style TwoDeeStrokeCollection fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TwoDeeStrokeCollections
  style TwoDeeStrokeCollections fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class WaterAndGroundProfile
  style WaterAndGroundProfile fill:#e6e6e6,stroke:#9a9a9a,color:#555
  GLWindow <|-- ShaderLab
  GLWindow <|-- TwoDeeElementEditor
  ShaderLab *-- ASCIIProfile
  ShaderLab *-- ElectroCloudsProfile
  ShaderLab *-- ElectronCloudsProfile
  ShaderLab *-- EmissionCloudsProfile
  ShaderLab *-- OldTVProfile
  ShaderLab *-- WaterAndGroundProfile
  ShaderLab o-- FBOColor
  TwoDeeElementEditor *-- Cartesiands
  TwoDeeElementEditor *-- TwoDeeStrokeCollections
  TwoDeeElementEditor o-- TwoDeeStroke
  TwoDeeElementEditor o-- TwoDeeStrokeCollection
```

## Utility
31 classes from BinPack.h, CSV.h, JSON.h, Profiler.h, SafeMediaLookup.h, macros.h.

```mermaid
classDiagram
  direction LR
  namespace file_BinPack_h {
    class Canvas
    class CanvasArray
    class Content
    class ContentAccumulator
    class Coord
    class DisjointRectCollection
    class GreatestWidthThenGreatestHeightSort
    class GuillotineBinPack
    class MakeHorizontal
    class Size
    class TopToBottomLeftToRightSort
    class UniformCanvasArrayBuilder
  }
  namespace file_CSV_h {
    class CSV
    class CSVHandle
    class CSVHandles
    class Spreadsheet
  }
  namespace file_JSON_h {
    class JSONNode
    class JSONNodeHandle
    class JSONNodeHandles
    class JSONNodes
    class JSONTree
    class JSONTrees
  }
  namespace file_Profiler_h {
    class CProfileSample
    class CProfileTimer
    class CProfiler
  }
  namespace file_SafeMediaLookup_h {
    class SafeImageElement
    class SafeImageLookup
    class SafeImageLookupInt
    class SafeSoundLookup
  }
  namespace file_macros_h {
    class matrix1d
    class matrix2d
  }
  class Strings
  style Strings fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class TSingleton
  style TSingleton fill:#e6e6e6,stroke:#9a9a9a,color:#555
  <<ListItem>> CSV
  <<Handle>> CSVHandle
  <<LinkedList>> CSVHandles
  <<ListItem>> JSONNode
  <<Handle>> JSONNodeHandle
  <<LinkedList>> JSONNodeHandles
  <<LinkedList>> JSONNodes
  <<ListItem>> JSONTree
  <<LinkedList>> JSONTrees
  <<ListItem>> SafeImageElement
  <<LinkedList>> SafeImageLookup
  <<LinkedList>> SafeImageLookupInt
  <<LinkedList>> SafeSoundLookup
  <<LinkedList>> Spreadsheet
  CProfileSample o-- CProfileTimer
  CProfiler o-- CProfileSample
  CProfiler o-- CProfileTimer
  CSVHandle o-- CSV
  CSVHandles "1" *-- "many" CSVHandle : list
  Canvas *-- Coord
  Content *-- Coord
  Content *-- Size
  JSONNode *-- JSONNodeHandles
  JSONNode o-- JSONTree
  JSONNodeHandle o-- JSONNode
  JSONNodeHandles "1" *-- "many" JSONNodeHandle : list
  JSONNodes o-- JSONTree
  JSONTree *-- JSONNodeHandles
  JSONTree *-- JSONNodes
  JSONTrees "1" *-- "many" JSONTree : list
  SafeImageLookup <|-- SafeImageLookupInt
  Spreadsheet "1" *-- "many" CSV : list
  Strings <|-- SafeSoundLookup
  TSingleton <|-- CProfiler
```

## Video
4 classes from VideoStream.h, VideoTexture.h.

```mermaid
classDiagram
  direction LR
  namespace file_VideoStream_h {
    class AVPacketQueue
    class AVPacketQueueItem
    class VideoStream
  }
  class Video
  class AudioProvider
  style AudioProvider fill:#e6e6e6,stroke:#9a9a9a,color:#555
  class WaveOut
  style WaveOut fill:#e6e6e6,stroke:#9a9a9a,color:#555
  AVPacketQueue o-- AVPacketQueueItem
  AudioProvider <|-- VideoStream
  Video *-- VideoStream
  VideoStream o-- AVPacketQueue
  VideoStream o-- WaveOut
```
