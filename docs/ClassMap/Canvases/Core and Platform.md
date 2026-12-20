---
title: Core and Platform
color: '#8b949e'
tags: [class-map, canvas]
---

**Core and Platform**: 251 classes from the Apolune engine, one card each. [[Home|Back to the subsystem map]] · [[Diagrams/Core and Platform|Mermaid class diagrams]]

Wires: **Parent** runs from a base class to the class derived from it, **Contains** from an owner to a member it holds by value, through `Zdis<>`, or as a list, and **References** from a class to one it points at (`Zp<>` or a raw pointer). Cards marked ⌖ stand for classes that live in another subsystem. Very common types (Blends, Cartesian, Cartesiand, Consulate, Crayon, GLImage, Indexed, Tween, Vertex, Vertexd, b2Vec2) are listed on each card instead of wired, because hundreds of wires to them would hide everything else.

## GameEngine
`class GameEngine : GLWindow`  
GameEngine.h line 19 · Framework / Abstractions
- References [[Canvases/Audio#Audio]]

## gl2D
`class gl2D`  
GLWindow.h line 293 · Framework / Abstractions

## GLWindow
`class GLWindow : ListItem`  
GLWindow.h line 48 · Framework / Abstractions
- Contains [[Canvases/OpenGL#FBOColorDepth]], `GLWindowChildren`
- References [[Canvases/Interface and GUI#Display]], `GLWindowManager`, [[Canvases/Interface and GUI#Interface]]
- Uses `Blends`, `Crayon`
- 156 derived classes

## GLWindowChildren
`class GLWindowChildren : LinkedList`  
GLWindow.h line 38 · Framework / Abstractions

## GLWindowManager
`class GLWindowManager : LinkedList`  
GLWindow.h line 229 · Framework / Abstractions
- References [[Canvases/Interface and GUI#Display]], `GLWindow`, [[Canvases/Interface and GUI#Interface]]

## GLWindowManagerTimer
`class GLWindowManagerTimer : HRTimer`  
GLWindow.h line 282 · Framework / Abstractions
- References `GLWindowManager`

## GLWindowStack
`class GLWindowStack : LinkedList`  
GLWindow.h line 325 · Framework / Abstractions

## GUILockButton
`class GUILockButton : fx_CoolButtonToggle`  
HUD.h line 50 · Framework / Abstractions
- References `HUDOverlayManager`

## HUD
`class HUD : HUDOverlayManager`  
HUD.h line 112 · Framework / Abstractions
- References `GUILockButton`, `HUDObject`, `OptionsToggle`

## OptionsToggle
`class OptionsToggle : fx_CoolButton`  
HUD.h line 83 · Framework / Abstractions

## HUDObject
`class HUDObject : ListItem`  
HUDOverlay.h line 31 · Framework / Abstractions
- References `GLWindow`

## HUDObjects
`class HUDObjects : LinkedList`  
HUDOverlay.h line 37 · Framework / Abstractions

## HUDOverlayManager
`class HUDOverlayManager : Proce55Viewer2d`  
HUDOverlay.h line 42 · Framework / Abstractions
- Contains `HUDObjects`
- 1 derived class

## Panes4
`class Panes4 : GLWindow`  
Panes.h line 20 · Framework / Abstractions
- References `GLWindow`

## PanesH
`class PanesH : GLWindow`  
Panes.h line 234 · Framework / Abstractions
- References `GLWindow`

## PanesV
`class PanesV : GLWindow`  
Panes.h line 381 · Framework / Abstractions
- References `GLWindow`

## Postprocessing
`class Postprocessing : LinkedList`  
Postprocessing.h line 38 · Framework / Abstractions
- Holds a list of `Postprocessor`

## Postprocessor
`class Postprocessor : ListItem`  
Postprocessing.h line 28 · Framework / Abstractions
- Contains [[Canvases/3D#Material]]
- References [[Canvases/Interface and GUI#Display]]
- 1 derived class

## WindowsAppFramework
`class WindowsAppFramework`  
AppFramework.h line 146 · Framework / Application

## Application
`class Application`  
Application.h line 17 · Framework / Application

## Hardware
`class Hardware`  
Hardware.h line 660 · Framework
- Contains `HardwareSettings`, `Joysticks`, `Monitors`, `Windows`

## HardwareSettings
`class HardwareSettings`  
Hardware.h line 55 · Framework

## Joystick
`class Joystick : ListItem`  
Hardware.h line 117 · Framework
- Contains `JoystickAxes`, `JoystickButtons`

## JoystickAxes
`class JoystickAxes : LinkedList`  
Hardware.h line 74 · Framework
- Holds a list of `JoystickAxis`

## JoystickAxis
`class JoystickAxis : ListItem`  
Hardware.h line 72 · Framework

## JoystickAxisHandle
`class JoystickAxisHandle : ListItem`  
Hardware.h line 74 · Framework
- References `JoystickAxis`

## JoystickAxisHandles
`class JoystickAxisHandles : LinkedList`  
Hardware.h line 74 · Framework
- Holds a list of `JoystickAxisHandle`

## JoystickButton
`class JoystickButton : ListItem`  
Hardware.h line 95 · Framework

## JoystickButtonHandle
`class JoystickButtonHandle : ListItem`  
Hardware.h line 97 · Framework
- References `JoystickButton`

## JoystickButtonHandles
`class JoystickButtonHandles : LinkedList`  
Hardware.h line 97 · Framework
- Holds a list of `JoystickButtonHandle`

## JoystickButtons
`class JoystickButtons : LinkedList`  
Hardware.h line 97 · Framework
- Holds a list of `JoystickButton`

## JoystickHandle
`class JoystickHandle : ListItem`  
Hardware.h line 138 · Framework
- References `Joystick`

## JoystickHandles
`class JoystickHandles : LinkedList`  
Hardware.h line 138 · Framework
- Holds a list of `JoystickHandle`

## Joysticks
`class Joysticks : LinkedList`  
Hardware.h line 138 · Framework
- Holds a list of `Joystick`
- Contains [[Canvases/Data and Color#ZIndexed]]

## Keyboard
`class Keyboard : ListItem`  
Hardware.h line 240 · Framework

## KeyboardHandle
`class KeyboardHandle : ListItem`  
Hardware.h line 250 · Framework
- References `Keyboard`

## KeyboardHandles
`class KeyboardHandles : LinkedList`  
Hardware.h line 250 · Framework
- Holds a list of `KeyboardHandle`

## Keyboards
`class Keyboards : LinkedList`  
Hardware.h line 250 · Framework
- Holds a list of `Keyboard`

## Mice
`class Mice : LinkedList`  
Hardware.h line 235 · Framework
- Holds a list of `Mouse`

## Monitor
`class Monitor : ListItem`  
Hardware.h line 280 · Framework
- Contains `VideoModes`, [[Canvases/Data and Color#ZIndexed]]
- Uses `Cartesian`

## MonitorHandle
`class MonitorHandle : ListItem`  
Hardware.h line 350 · Framework
- References `Monitor`

## MonitorHandles
`class MonitorHandles : LinkedList`  
Hardware.h line 350 · Framework
- Holds a list of `MonitorHandle`

## Monitors
`class Monitors : LinkedList`  
Hardware.h line 350 · Framework
- Holds a list of `Monitor`

## Mouse
`class Mouse : ListItem`  
Hardware.h line 218 · Framework
- Contains `MouseCursors`
- Uses `Cartesiand`

## MouseCursor
`class MouseCursor : ListItem`  
Hardware.h line 172 · Framework
- Uses `Cartesian`

## MouseCursorHandle
`class MouseCursorHandle : ListItem`  
Hardware.h line 178 · Framework
- References `MouseCursor`

## MouseCursorHandles
`class MouseCursorHandles : LinkedList`  
Hardware.h line 178 · Framework
- Holds a list of `MouseCursorHandle`

## MouseCursors
`class MouseCursors : LinkedList`  
Hardware.h line 178 · Framework
- Holds a list of `MouseCursor`

## MouseHandle
`class MouseHandle : ListItem`  
Hardware.h line 235 · Framework
- References `Mouse`

## MouseHandles
`class MouseHandles : LinkedList`  
Hardware.h line 235 · Framework
- Holds a list of `MouseHandle`

## VideoMode
`class VideoMode : ListItem`  
Hardware.h line 260 · Framework
- Uses `Cartesian`

## VideoModeHandle
`class VideoModeHandle : ListItem`  
Hardware.h line 271 · Framework
- References `VideoMode`

## VideoModeHandles
`class VideoModeHandles : LinkedList`  
Hardware.h line 271 · Framework
- Holds a list of `VideoModeHandle`

## VideoModes
`class VideoModes : LinkedList`  
Hardware.h line 271 · Framework
- Holds a list of `VideoMode`

## Window
`class Window : ListItem`  
Hardware.h line 520 · Framework
- Contains `Keyboard`, `Mouse`, `WindowSettings`

## WindowEvent
`class WindowEvent : ListItem`  
Hardware.h line 386 · Framework

## WindowEventHandle
`class WindowEventHandle : ListItem`  
Hardware.h line 388 · Framework
- References `WindowEvent`

## WindowEventHandles
`class WindowEventHandles : LinkedList`  
Hardware.h line 388 · Framework
- Holds a list of `WindowEventHandle`

## WindowEvents
`class WindowEvents : LinkedList`  
Hardware.h line 388 · Framework
- Holds a list of `WindowEvent`

## WindowHandle
`class WindowHandle : ListItem`  
Hardware.h line 613 · Framework
- References `Window`

## WindowHandles
`class WindowHandles : LinkedList`  
Hardware.h line 613 · Framework
- Holds a list of `WindowHandle`

## Windows
`class Windows : LinkedList`  
Hardware.h line 613 · Framework
- Holds a list of `Window`

## WindowSettings
`class WindowSettings : ListItem`  
Hardware.h line 394 · Framework
- References `HardwareSettings`

## WindowSettingses
`class WindowSettingses : LinkedList`  
Hardware.h line 517 · Framework
- Holds a list of `WindowSettings`

## WindowSettingsHandle
`class WindowSettingsHandle : ListItem`  
Hardware.h line 517 · Framework
- References `WindowSettings`

## WindowSettingsHandles
`class WindowSettingsHandles : LinkedList`  
Hardware.h line 517 · Framework
- Holds a list of `WindowSettingsHandle`

## SteamAchievement
`class SteamAchievement : ListItem`  
Steamworks.h line 414 · Framework
- Uses `GLImage`

## SteamAchievementDefinition
`class SteamAchievementDefinition : ListItem`  
Steamworks.h line 380 · Framework

## SteamAchievementDefinitionHandle
`class SteamAchievementDefinitionHandle : ListItem`  
Steamworks.h line 381 · Framework
- References `SteamAchievementDefinition`

## SteamAchievementDefinitionHandles
`class SteamAchievementDefinitionHandles : LinkedList`  
Steamworks.h line 381 · Framework
- Holds a list of `SteamAchievementDefinitionHandle`

## SteamAchievementDefinitions
`class SteamAchievementDefinitions : LinkedList`  
Steamworks.h line 381 · Framework
- Holds a list of `SteamAchievementDefinition`

## SteamAchievementHandle
`class SteamAchievementHandle : ListItem`  
Steamworks.h line 419 · Framework
- References `SteamAchievement`

## SteamAchievementHandles
`class SteamAchievementHandles : LinkedList`  
Steamworks.h line 419 · Framework
- Holds a list of `SteamAchievementHandle`

## SteamAchievements
`class SteamAchievements : LinkedList`  
Steamworks.h line 419 · Framework
- Holds a list of `SteamAchievement`

## SteamChatRoom
`class SteamChatRoom : SteamNode`  
Steamworks.h line 949 · Framework

## SteamChatRoomHandle
`class SteamChatRoomHandle : ListItem`  
Steamworks.h line 950 · Framework
- References `SteamChatRoom`

## SteamChatRoomHandles
`class SteamChatRoomHandles : LinkedList`  
Steamworks.h line 950 · Framework
- Holds a list of `SteamChatRoomHandle`

## SteamChatRooms
`class SteamChatRooms : LinkedList`  
Steamworks.h line 950 · Framework
- Holds a list of `SteamChatRoom`

## SteamClientBeginAuthentication_t
`struct SteamClientBeginAuthentication_t`  
Steamworks.h line 763 · Framework

## SteamClientInitiateConnection_t
`struct SteamClientInitiateConnection_t`  
Steamworks.h line 755 · Framework

## SteamClientLeavingServer_t
`struct SteamClientLeavingServer_t`  
Steamworks.h line 795 · Framework

## SteamClientPing_t
`struct SteamClientPing_t`  
Steamworks.h line 803 · Framework

## SteamClientSendLocalUpdate_t
`struct SteamClientSendLocalUpdate_t`  
Steamworks.h line 783 · Framework

## SteamDLC
`class SteamDLC : SteamNode`  
Steamworks.h line 976 · Framework

## SteamDLCDefinition
`class SteamDLCDefinition : SteamNode`  
Steamworks.h line 964 · Framework

## SteamDLCDefinitionHandle
`class SteamDLCDefinitionHandle : ListItem`  
Steamworks.h line 966 · Framework
- References `SteamDLCDefinition`

## SteamDLCDefinitionHandles
`class SteamDLCDefinitionHandles : LinkedList`  
Steamworks.h line 966 · Framework
- Holds a list of `SteamDLCDefinitionHandle`

## SteamDLCDefinitions
`class SteamDLCDefinitions : LinkedList`  
Steamworks.h line 966 · Framework
- Holds a list of `SteamDLCDefinition`

## SteamDLCHandle
`class SteamDLCHandle : ListItem`  
Steamworks.h line 978 · Framework
- References `SteamDLC`

## SteamDLCHandles
`class SteamDLCHandles : LinkedList`  
Steamworks.h line 978 · Framework
- Holds a list of `SteamDLCHandle`

## SteamDLCs
`class SteamDLCs : LinkedList`  
Steamworks.h line 978 · Framework
- Holds a list of `SteamDLC`

## SteamFavoriteGame
`class SteamFavoriteGame : ListItem`  
Steamworks.h line 442 · Framework

## SteamFavoriteGameHandle
`class SteamFavoriteGameHandle : ListItem`  
Steamworks.h line 459 · Framework
- References `SteamFavoriteGame`

## SteamFavoriteGameHandles
`class SteamFavoriteGameHandles : LinkedList`  
Steamworks.h line 459 · Framework
- Holds a list of `SteamFavoriteGameHandle`

## SteamFavoriteGames
`class SteamFavoriteGames : LinkedList`  
Steamworks.h line 459 · Framework
- Holds a list of `SteamFavoriteGame`

## SteamGame
`class SteamGame : ListItem`  
Steamworks.h line 602 · Framework

## SteamGameHandle
`class SteamGameHandle : ListItem`  
Steamworks.h line 603 · Framework
- References `SteamGame`

## SteamGameHandles
`class SteamGameHandles : LinkedList`  
Steamworks.h line 603 · Framework
- Holds a list of `SteamGameHandle`

## SteamGames
`class SteamGames : LinkedList`  
Steamworks.h line 603 · Framework
- Holds a list of `SteamGame`

## SteamLeaderboard
`class SteamLeaderboard : SteamNode`  
Steamworks.h line 370 · Framework

## SteamLeaderboardHandle
`class SteamLeaderboardHandle : ListItem`  
Steamworks.h line 371 · Framework
- References `SteamLeaderboard`

## SteamLeaderboardHandles
`class SteamLeaderboardHandles : LinkedList`  
Steamworks.h line 371 · Framework
- Holds a list of `SteamLeaderboardHandle`

## SteamLeaderboards
`class SteamLeaderboards : LinkedList`  
Steamworks.h line 371 · Framework
- Holds a list of `SteamLeaderboard`

## SteamLobbies
`class SteamLobbies : LinkedList`  
Steamworks.h line 353 · Framework
- Holds a list of `SteamLobby`

## SteamLobby
`class SteamLobby : SteamNode`  
Steamworks.h line 239 · Framework
- Contains `SteamLobbyChats`, `SteamProfiles`

## SteamLobbyChat
`class SteamLobbyChat : ListItem`  
Steamworks.h line 136 · Framework

## SteamLobbyChatHandle
`class SteamLobbyChatHandle : ListItem`  
Steamworks.h line 137 · Framework
- References `SteamLobbyChat`

## SteamLobbyChatHandles
`class SteamLobbyChatHandles : LinkedList`  
Steamworks.h line 137 · Framework
- Holds a list of `SteamLobbyChatHandle`

## SteamLobbyChats
`class SteamLobbyChats : LinkedList`  
Steamworks.h line 137 · Framework
- Holds a list of `SteamLobbyChat`

## SteamLobbyHandle
`class SteamLobbyHandle : ListItem`  
Steamworks.h line 353 · Framework
- References `SteamLobby`

## SteamLobbyHandles
`class SteamLobbyHandles : LinkedList`  
Steamworks.h line 353 · Framework
- Holds a list of `SteamLobbyHandle`

## SteamLobbySearchCriteria
`class SteamLobbySearchCriteria : ListItem`  
Steamworks.h line 155 · Framework

## SteamLobbySearchCriteriaHandle
`class SteamLobbySearchCriteriaHandle : ListItem`  
Steamworks.h line 166 · Framework
- References `SteamLobbySearchCriteria`

## SteamLobbySearchCriteriaHandles
`class SteamLobbySearchCriteriaHandles : LinkedList`  
Steamworks.h line 166 · Framework
- Holds a list of `SteamLobbySearchCriteriaHandle`

## SteamLobbySearchCriterias
`class SteamLobbySearchCriterias : LinkedList`  
Steamworks.h line 166 · Framework
- Holds a list of `SteamLobbySearchCriteria`

## SteamNode
`class SteamNode : ListItem`  
Steamworks.h line 122 · Framework
- 9 derived classes

## SteamNodeHandle
`class SteamNodeHandle : ListItem`  
Steamworks.h line 125 · Framework
- References `SteamNode`

## SteamNodeHandles
`class SteamNodeHandles : LinkedList`  
Steamworks.h line 125 · Framework
- Holds a list of `SteamNodeHandle`

## SteamNodes
`class SteamNodes : LinkedList`  
Steamworks.h line 125 · Framework
- Holds a list of `SteamNode`

## SteamP2P
`class SteamP2P : SteamNode`  
Steamworks.h line 828 · Framework

## SteamP2PHandle
`class SteamP2PHandle : ListItem`  
Steamworks.h line 920 · Framework
- References `SteamP2P`

## SteamP2PHandles
`class SteamP2PHandles : LinkedList`  
Steamworks.h line 920 · Framework
- Holds a list of `SteamP2PHandle`

## SteamP2Ps
`class SteamP2Ps : LinkedList`  
Steamworks.h line 920 · Framework
- Holds a list of `SteamP2P`

## SteamP2PSendingTicket_t
`class SteamP2PSendingTicket_t`  
Steamworks.h line 811 · Framework

## SteamProfile
`class SteamProfile : ListItem`  
Steamworks.h line 129 · Framework
- Uses `GLImage`

## SteamProfileHandle
`class SteamProfileHandle : ListItem`  
Steamworks.h line 133 · Framework
- References `SteamProfile`

## SteamProfileHandles
`class SteamProfileHandles : LinkedList`  
Steamworks.h line 133 · Framework
- Holds a list of `SteamProfileHandle`

## SteamProfiles
`class SteamProfiles : LinkedList`  
Steamworks.h line 133 · Framework
- Holds a list of `SteamProfile`

## SteamRequest
`class SteamRequest : ListItem`  
Steamworks.h line 1194 · Framework
- Contains `SteamRequestCallback`

## SteamRequestCallback
`class SteamRequestCallback`  
Steamworks.h line 981 · Framework
- References `SteamAchievement`, `SteamAchievements`, `SteamChatRoom`, `SteamChatRooms`, `SteamDLC`, `SteamDLCs`, `SteamGame`, `SteamGames`, `SteamLeaderboard`, `SteamLeaderboards`, `SteamLobbies`, `SteamLobby`, `SteamP2P`, `SteamP2Ps`, `SteamProfile`, `SteamProfiles`, `SteamService`, `SteamServices`, `SteamStat`, `SteamStats`, `SteamStorage`, `SteamStorages`, `SteamVoice`, `SteamVoices`, `SteamWorkshopItem`, `SteamWorkshopItems`

## SteamRequestHandle
`class SteamRequestHandle : ListItem`  
Steamworks.h line 1208 · Framework
- References `SteamRequest`

## SteamRequestHandles
`class SteamRequestHandles : LinkedList`  
Steamworks.h line 1208 · Framework
- Holds a list of `SteamRequestHandle`

## SteamRequests
`class SteamRequests : LinkedList`  
Steamworks.h line 1208 · Framework
- Holds a list of `SteamRequest`

## SteamServerExiting_t
`struct SteamServerExiting_t`  
Steamworks.h line 739 · Framework

## SteamServerFailAuthentication_t
`struct SteamServerFailAuthentication_t`  
Steamworks.h line 710 · Framework

## SteamServerListResponse
`class SteamServerListResponse : ISteamMatchmakingServerListResponse`  
Steamworks.h line 475 · Framework
- References `SteamServices`

## SteamServerPassAuthentication_t
`struct SteamServerPassAuthentication_t`  
Steamworks.h line 719 · Framework

## SteamServerPingResponse
`class SteamServerPingResponse : ISteamMatchmakingPingResponse`  
Steamworks.h line 488 · Framework
- References `SteamService`

## SteamServerPingResponse_t
`struct SteamServerPingResponse_t`  
Steamworks.h line 747 · Framework

## SteamServerPlayer
`class SteamServerPlayer : ListItem`  
Steamworks.h line 511 · Framework

## SteamServerPlayerHandle
`class SteamServerPlayerHandle : ListItem`  
Steamworks.h line 514 · Framework
- References `SteamServerPlayer`

## SteamServerPlayerHandles
`class SteamServerPlayerHandles : LinkedList`  
Steamworks.h line 514 · Framework
- Holds a list of `SteamServerPlayerHandle`

## SteamServerPlayers
`class SteamServerPlayers : LinkedList`  
Steamworks.h line 514 · Framework
- Holds a list of `SteamServerPlayer`

## SteamServerPlayersResponse
`class SteamServerPlayersResponse : ISteamMatchmakingPlayersResponse`  
Steamworks.h line 495 · Framework
- References `SteamService`

## SteamServerRulesResponse
`class SteamServerRulesResponse : ISteamMatchmakingRulesResponse`  
Steamworks.h line 503 · Framework
- References `SteamService`

## SteamServerSendInfo_t
`struct SteamServerSendInfo_t`  
Steamworks.h line 689 · Framework

## SteamServerUpdateWorld_t
`struct SteamServerUpdateWorld_t`  
Steamworks.h line 730 · Framework

## SteamService
`class SteamService : ListItem`  
Steamworks.h line 525 · Framework
- Contains `SteamServerPingResponse`, `SteamServerPlayers`, `SteamServerPlayersResponse`, `SteamServerRulesResponse`

## SteamServiceHandle
`class SteamServiceHandle : ListItem`  
Steamworks.h line 580 · Framework
- References `SteamService`

## SteamServiceHandles
`class SteamServiceHandles : LinkedList`  
Steamworks.h line 580 · Framework
- Holds a list of `SteamServiceHandle`

## SteamServices
`class SteamServices : LinkedList`  
Steamworks.h line 580 · Framework
- Holds a list of `SteamService`

## SteamStat
`class SteamStat : ListItem`  
Steamworks.h line 435 · Framework

## SteamStatDefinition
`class SteamStatDefinition : ListItem`  
Steamworks.h line 423 · Framework

## SteamStatDefinitionHandle
`class SteamStatDefinitionHandle : ListItem`  
Steamworks.h line 425 · Framework
- References `SteamStatDefinition`

## SteamStatDefinitionHandles
`class SteamStatDefinitionHandles : LinkedList`  
Steamworks.h line 425 · Framework
- Holds a list of `SteamStatDefinitionHandle`

## SteamStatDefinitions
`class SteamStatDefinitions : LinkedList`  
Steamworks.h line 425 · Framework
- Holds a list of `SteamStatDefinition`

## SteamStatHandle
`class SteamStatHandle : ListItem`  
Steamworks.h line 438 · Framework
- References `SteamStat`

## SteamStatHandles
`class SteamStatHandles : LinkedList`  
Steamworks.h line 438 · Framework
- Holds a list of `SteamStatHandle`

## SteamStats
`class SteamStats : LinkedList`  
Steamworks.h line 438 · Framework
- Holds a list of `SteamStat`

## SteamStorage
`class SteamStorage : SteamNode`  
Steamworks.h line 954 · Framework

## SteamStorageHandle
`class SteamStorageHandle : ListItem`  
Steamworks.h line 955 · Framework
- References `SteamStorage`

## SteamStorageHandles
`class SteamStorageHandles : LinkedList`  
Steamworks.h line 955 · Framework
- Holds a list of `SteamStorageHandle`

## SteamStorages
`class SteamStorages : LinkedList`  
Steamworks.h line 955 · Framework
- Holds a list of `SteamStorage`

## SteamVoice
`class SteamVoice : SteamNode`  
Steamworks.h line 944 · Framework

## SteamVoiceChatData_t
`struct SteamVoiceChatData_t`  
Steamworks.h line 932 · Framework

## SteamVoiceChatPing_t
`struct SteamVoiceChatPing_t`  
Steamworks.h line 924 · Framework

## SteamVoiceHandle
`class SteamVoiceHandle : ListItem`  
Steamworks.h line 945 · Framework
- References `SteamVoice`

## SteamVoiceHandles
`class SteamVoiceHandles : LinkedList`  
Steamworks.h line 945 · Framework
- Holds a list of `SteamVoiceHandle`

## SteamVoices
`class SteamVoices : LinkedList`  
Steamworks.h line 945 · Framework
- Holds a list of `SteamVoice`

## SteamWorks
`class SteamWorks`  
Steamworks.h line 1237 · Framework
- Contains `SteamAchievements`, `SteamChatRooms`, `SteamFavoriteGames`, `SteamLeaderboards`, `SteamLobbies`, `SteamLobbySearchCriterias`, `SteamP2Ps`, `SteamProfile`, `SteamRequests`, `SteamService`, `SteamStats`, `SteamStorages`, `SteamVoices`

## SteamWorkshopItem
`class SteamWorkshopItem : SteamNode`  
Steamworks.h line 959 · Framework

## SteamWorkshopItemHandle
`class SteamWorkshopItemHandle : ListItem`  
Steamworks.h line 960 · Framework
- References `SteamWorkshopItem`

## SteamWorkshopItemHandles
`class SteamWorkshopItemHandles : LinkedList`  
Steamworks.h line 960 · Framework
- Holds a list of `SteamWorkshopItemHandle`

## SteamWorkshopItems
`class SteamWorkshopItems : LinkedList`  
Steamworks.h line 960 · Framework
- Holds a list of `SteamWorkshopItem`

## AudioProvider
`class AudioProvider`  
waveout.h line 25 · Framework
- 1 derived class

## WaveOut
`class WaveOut`  
waveout.h line 31 · Framework
- References `AudioProvider`

## cHaltonSequence3
`struct cHaltonSequence3`  
IncrementalHalton.h line 34 · Framework / Randomness

## MT19937intRand
`class MT19937intRand`  
Randoms.h line 75 · Framework / Randomness
- Uses `Indexed`

## Random
`struct Random : ListItem`  
Randoms.h line 334 · Framework / Randomness
- Contains `MT19937intRand`
- Uses `Indexed`

## Randoms
`class Randoms : LinkedList`  
Randoms.h line 472 · Framework / Randomness
- Holds a list of `Random`
- Contains `Ziggurat`

## randSet
`struct randSet`  
Randoms.h line 325 · Framework / Randomness
- Uses `Indexed`

## Ziggurat
`class Ziggurat`  
Randoms.h line 203 · Framework / Randomness

## CDate
`class CDate`  
CDateTime.h line 234 · Framework / System

## CDateTime
`class CDateTime`  
CDateTime.h line 502 · Framework / System
- Contains `CDate`, `CTime`

## CTime
`class CTime`  
CDateTime.h line 41 · Framework / System

## CCommandLine
`class CCommandLine`  
CommandLine.h line 22 · Framework / System

## CTimer
`class CTimer`  
CTimer.h line 26 · Framework / System

## Derar
`class Derar`  
Derar.h line 28 · Framework / System

## GetTotalMemory
`class GetTotalMemory`  
GetTotalMemory.h line 22 · Framework / System

## HRTimer
`class HRTimer : ListItem`  
HRTimer.h line 23 · Framework / System
- 1 derived class

## Timers
`class Timers : LinkedList`  
HRTimer.h line 44 · Framework / System

## LoadingSequence
`class LoadingSequence : GLWindow`  
LoadingSequence.h line 34 · Framework / System
- 3 derived classes

## LoadingSequenceThread
`class LoadingSequenceThread : pThread`  
LoadingSequence.h line 73 · Framework / System
- 3 derived classes

## ThreadedLoadingSequence
`class ThreadedLoadingSequence : GLWindow`  
LoadingSequence.h line 83 · Framework / System
- 3 derived classes

## pThread
`class pThread : ListItem`  
pThread.h line 48 · Framework / System
- 4 derived classes

## pThreads
`class pThreads : LinkedList`  
pThread.h line 79 · Framework / System

## TSCTime
`class TSCTime`  
TSCTime.h line 104 · Framework / System

## AuthRequest
`class AuthRequest : WebPage`  
WebAPI.h line 45 · Framework / System

## DelayedWebFormRequest
`class DelayedWebFormRequest`  
WebPage.h line 228 · Framework / System
- Contains `WebForm`

## MemoryStruct
`struct MemoryStruct`  
WebPage.h line 62 · Framework / System

## RemoteFileHTTP
`class RemoteFileHTTP`  
WebPage.h line 218 · Framework / System

## WebForm
`class WebForm : LinkedList`  
WebPage.h line 92 · Framework / System

## WebFormElement
`class WebFormElement : ListItem`  
WebPage.h line 82 · Framework / System

## WebPage
`class WebPage : pThread`  
WebPage.h line 187 · Framework / System
- Contains `MemoryStruct`
- 1 derived class

## Delay
`class Delay`  
Delay.h line 25 · Framework / Time

## DelayString
`class DelayString : ListItem`  
Delay.h line 69 · Framework / Time
- Contains `Delay`

## DelayStringHandle
`class DelayStringHandle : ListItem`  
Delay.h line 77 · Framework / Time
- References `DelayString`

## DelayStringHandles
`class DelayStringHandles : LinkedList`  
Delay.h line 77 · Framework / Time
- Holds a list of `DelayStringHandle`

## DelayStrings
`class DelayStrings : LinkedList`  
Delay.h line 77 · Framework / Time
- Holds a list of `DelayString`

## Stopwatch
`class Stopwatch : ListItem`  
Stopwatch.h line 18 · Framework / Time

## Stopwatches
`class Stopwatches : LinkedList`  
Stopwatch.h line 47 · Framework / Time

## Tween
`class Tween : ListItem`  
Tween.h line 28 · Framework / Time
- Contains [[Canvases/OpenGL#DisplayList]]
- Uses `Indexed`

## Tweens
`class Tweens : LinkedList`  
Tweens.h line 22 · Framework / Time
- Uses `Tween`

## TweenToTexture
`class TweenToTexture : ProceduralImage`  
Tweens.h line 109 · Framework / Time
- Uses `Tween`

## ShaderLab
`class ShaderLab : GLWindow`  
ShaderLab.h line 55 · Framework / Tools
- Contains [[Canvases/Shaders#ASCIIProfile]], [[Canvases/Shaders#ElectroCloudsProfile]], [[Canvases/Shaders#ElectronCloudsProfile]], [[Canvases/Shaders#EmissionCloudsProfile]], [[Canvases/Shaders#OldTVProfile]], [[Canvases/Shaders#WaterAndGroundProfile]]
- References [[Canvases/OpenGL#FBOColor]]
- Uses `GLImage`

## TwoDeeElementEditor
`class TwoDeeElementEditor : GLWindow`  
TwoDeeElementEditor.h line 21 · Framework / Tools
- Contains [[Canvases/3D#Cartesiands]], [[Canvases/2D#TwoDeeStrokeCollections]]
- References [[Canvases/2D#TwoDeeStroke]], [[Canvases/2D#TwoDeeStrokeCollection]]
- Uses `Cartesiand`, `Crayon`, `GLImage`

## Canvas
`class Canvas`  
BinPack.h line 391 · Framework / Utility · template
- Contains `Coord`

## CanvasArray
`class CanvasArray`  
BinPack.h line 559 · Framework / Utility · template

## Content
`class Content`  
BinPack.h line 369 · Framework / Utility · template
- Contains `Coord`, `Size`

## ContentAccumulator
`class ContentAccumulator`  
BinPack.h line 491 · Framework / Utility · template

## Coord
`class Coord`  
BinPack.h line 352 · Framework / Utility

## DisjointRectCollection
`class DisjointRectCollection`  
BinPack.h line 42 · Framework / Utility

## GreatestWidthThenGreatestHeightSort
`struct GreatestWidthThenGreatestHeightSort`  
BinPack.h line 520 · Framework / Utility

## GuillotineBinPack
`class GuillotineBinPack`  
BinPack.h line 75 · Framework / Utility

## MakeHorizontal
`struct MakeHorizontal`  
BinPack.h line 529 · Framework / Utility

## Size
`class Size`  
BinPack.h line 341 · Framework / Utility

## TopToBottomLeftToRightSort
`struct TopToBottomLeftToRightSort`  
BinPack.h line 480 · Framework / Utility

## UniformCanvasArrayBuilder
`class UniformCanvasArrayBuilder`  
BinPack.h line 548 · Framework / Utility · template

## CSV
`class CSV : ListItem`  
CSV.h line 20 · Framework / Utility
- Uses `Indexed`

## CSVHandle
`class CSVHandle : ListItem`  
CSV.h line 105 · Framework / Utility
- References `CSV`

## CSVHandles
`class CSVHandles : LinkedList`  
CSV.h line 105 · Framework / Utility
- Holds a list of `CSVHandle`

## Spreadsheet
`class Spreadsheet : LinkedList`  
CSV.h line 105 · Framework / Utility
- Holds a list of `CSV`

## JSONNode
`class JSONNode : ListItem`  
JSON.h line 24 · Framework / Utility
- Contains `JSONNodeHandles`
- References `JSONTree`

## JSONNodeHandle
`class JSONNodeHandle : ListItem`  
JSON.h line 41 · Framework / Utility
- References `JSONNode`

## JSONNodeHandles
`class JSONNodeHandles : LinkedList`  
JSON.h line 41 · Framework / Utility
- Holds a list of `JSONNodeHandle`

## JSONNodes
`class JSONNodes : LinkedList`  
JSON.h line 43 · Framework / Utility
- References `JSONTree`

## JSONTree
`class JSONTree : ListItem`  
JSON.h line 79 · Framework / Utility
- Contains `JSONNodeHandles`, `JSONNodes`

## JSONTrees
`class JSONTrees : LinkedList`  
JSON.h line 144 · Framework / Utility
- Holds a list of `JSONTree`

## matrix1d
`struct matrix1d`  
macros.h line 142 · Framework / Utility · template

## matrix2d
`struct matrix2d`  
macros.h line 105 · Framework / Utility · template
- 2 derived classes

## CProfiler
`class CProfiler : TSingleton`  
Profiler.h line 116 · Framework / Utility
- References `CProfileSample`, `CProfileTimer`

## CProfileSample
`class CProfileSample`  
Profiler.h line 144 · Framework / Utility
- References `CProfileTimer`

## CProfileTimer
`class CProfileTimer`  
Profiler.h line 41 · Framework / Utility

## SafeImageElement
`class SafeImageElement : ListItem`  
SafeMediaLookup.h line 21 · Framework / Utility
- Uses `GLImage`

## SafeImageLookup
`class SafeImageLookup : LinkedList`  
SafeMediaLookup.h line 45 · Framework / Utility · template
- Uses `GLImage`
- 1 derived class

## SafeImageLookupInt
`class SafeImageLookupInt : SafeImageLookup`  
SafeMediaLookup.h line 155 · Framework / Utility

## SafeSoundLookup
`class SafeSoundLookup : Strings`  
SafeMediaLookup.h line 159 · Framework / Utility

## AVPacketQueue
`class AVPacketQueue`  
VideoStream.h line 97 · Framework / Video
- References `AVPacketQueueItem`

## AVPacketQueueItem
`class AVPacketQueueItem`  
VideoStream.h line 80 · Framework / Video

## VideoStream
`class VideoStream : AudioProvider`  
VideoStream.h line 25 · Framework / Video
- References `AVPacketQueue`, `WaveOut`

## Video
`class Video`  
VideoTexture.h line 20 · Framework / Video
- Contains `VideoStream`

## ASCIIProfile (in Shaders)
Defined in [[Canvases/Shaders#ASCIIProfile]] (ASCIIShader.h line 23).

## Audio (in Audio)
Defined in [[Canvases/Audio#Audio]] (Audio.h line 2037).

## Cartesiands (in 3D)
Defined in [[Canvases/3D#Cartesiands]] (Cartesian.h line 979).

## Display (in Interface and GUI)
Defined in [[Canvases/Interface and GUI#Display]] (Display.h line 24).

## DisplayList (in OpenGL)
Defined in [[Canvases/OpenGL#DisplayList]] (DisplayList.h line 63).

## ElectroCloudsProfile (in Shaders)
Defined in [[Canvases/Shaders#ElectroCloudsProfile]] (SpaceShaders.h line 318).

## ElectronCloudsProfile (in Shaders)
Defined in [[Canvases/Shaders#ElectronCloudsProfile]] (SpaceShaders.h line 2708).

## EmissionCloudsProfile (in Shaders)
Defined in [[Canvases/Shaders#EmissionCloudsProfile]] (SpaceShaders.h line 220).

## FBOColor (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColor]] (FBO.h line 1036).

## FBOColorDepth (in OpenGL)
Defined in [[Canvases/OpenGL#FBOColorDepth]] (FBO.h line 1115).

## fx_CoolButton (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_CoolButton]] (fx_Buttons.h line 44).

## fx_CoolButtonToggle (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#fx_CoolButtonToggle]] (fx_Buttons.h line 751).

## Interface (in Interface and GUI)
Defined in [[Canvases/Interface and GUI#Interface]] (Interface.h line 1222).

## Material (in 3D)
Defined in [[Canvases/3D#Material]] (Material.h line 83).

## OldTVProfile (in Shaders)
Defined in [[Canvases/Shaders#OldTVProfile]] (TVShader.h line 75).

## Proce55Viewer2d (in Proce55 Processes)
Defined in [[Canvases/Proce55 Processes#Proce55Viewer2d]] (Proce55Viewer2d.h line 26).

## ProceduralImage (in 2D)
Defined in [[Canvases/2D#ProceduralImage]] (ImageProcess.h line 282).

## Strings (in Data and Color)
Defined in [[Canvases/Data and Color#Strings]] (Strings.h line 165).

## TSingleton (in Data and Color)
Defined in [[Canvases/Data and Color#TSingleton]] (Singleton.h line 42).

## TwoDeeStroke (in 2D)
Defined in [[Canvases/2D#TwoDeeStroke]] (Art2d.h line 188).

## TwoDeeStrokeCollection (in 2D)
Defined in [[Canvases/2D#TwoDeeStrokeCollection]] (Art2d.h line 569).

## TwoDeeStrokeCollections (in 2D)
Defined in [[Canvases/2D#TwoDeeStrokeCollections]] (Art2d.h line 581).

## WaterAndGroundProfile (in Shaders)
Defined in [[Canvases/Shaders#WaterAndGroundProfile]] (SpaceShaders.h line 44).

## ZIndexed (in Data and Color)
Defined in [[Canvases/Data and Color#ZIndexed]] (ZIndexed.h line 22).
