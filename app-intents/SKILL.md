---
name: app-intents
description: >
  App Intents in an app built by the hypermodular method. The entity,
  its query, and the intents are data the system fills and runs, so
  they are declared at the data level, in the data coupling layer, and
  `AppCore` keeps only the features. The root has three words for
  them. `register`, as the `App` is made, gives an intent and a query
  the contracts they read with `@Dependency`. `inject` in `body` gives the
  views the same contracts. `redirect` in `body` sends an intent that
  SwiftUI hands to the scene, whole, into one `@FlowUp` flow, and the
  node that owns the state listens. Covers where each part lives, the
  dependency built for iOS that hears the scene, so that no file
  checks the platform, an entity that reads the store through
  `@ComputedProperty`, what adding an intent costs, and how each part
  is tested by its log. Use when adding or reviewing an
  `AppIntent`, `OpenIntent`, `TargetContentProvidingIntent`,
  `.onAppIntentExecution`, `AppEntity`, `EntityQuery`,
  `@ComputedProperty`, `AppShortcutsProvider`, `@Dependency`,
  `AppDependencyManager`, or `AppIntentsTesting`, or when Siri,
  Shortcuts, Spotlight, a widget button, a control, or a Live Activity
  button must reach an app built with the data-coupling skill.
---

# app-intents: register, inject, redirect

Read the data-coupling skill first. This file says how App Intents
meet that method. Apple's two skills, `app-intents-specialist` and
`app-intents-whats-new-27`, are the reference for the framework's API,
the phrases, the entity rules, and the errors. Where this file and
one of those disagree about the framework, Apple's is right. Where
they disagree about where code lives or what holds state, this file
is the method's answer. Apple's examples reach a shared store object
from `perform()`. Here an intent reaches nothing it was not handed.

What is stated here as a fact was measured, on Xcode 27.2 with Swift
6.4.2, in the iPhone simulator on iOS 27.2, with swift-core-flow 1.4.3.
The store's part, how it is registered and what a write shows, was
measured on iOS 27.3.
The code in "The example" was built for the Mac and for iOS, and its
plain tests and its hosted scenario test ran. Each delivery was
measured in a copy of it that seeds one plant at launch and counts
what the listener hears. A sentence that rests on Apple's
documentation says so.

Everything here is written in the app, by hand. swift-core-flow has no
part made for App Intents.

## The model

The system builds an intent and runs it. The intent has no parent and
is in no tree. It still has the shape of a node.

| A view | An intent |
|---|---|
| its initializer's arguments | its `@Parameter` properties, filled by the system |
| `@Environment(\.dbService)` | `@Dependency var dbService: DbService` |
| a closure a button calls | `perform()` |
| the root sets the value in `body` | the root registers the value as the `App` is made |

So an intent is tested as a node is, by its log. It is not a node of
the tree, though. The tree is built top-down in `AppCore`, and no
parent dictates an intent. An intent is data the system fills and
runs, so it is declared at the data level.

There are two kinds, told apart by what has to happen.

- **The screen has to react.** "Open the fern." The intent opens the
  app. SwiftUI hands it to the scene, the root redirects it into a
  flow, and the node that owns the state listens.
- **Work is done, or a value is answered, with no screen.** "Water the
  fern." The intent calls a contract and returns.

They differ because of one measured fact. **A launch by the system for
an intent that does not open the app builds no scene.** `App.init`
ran, then the entity's query and `perform()`. The `App`'s `body` was
not called, no view was built, and no task started. So what such an
intent uses has to exist without the tree.

## The root's three words

The root serves intents with three words, each one line that names
what it serves.

| Word | Where the root writes it | What it does | Who reads the result |
|---|---|---|---|
| `register` | `App.init`, one line for each dependency an intent reads | adds the dependency's contracts to Apple's registry, each as a provider Apple calls when an intent asks for it | an intent and an entity's query, with `@Dependency` |
| `inject` | `body`, one line for each dependency | opens the store for the scene and sets the same contracts in the environment over it | a view, with `@Environment` |
| `redirect` | `body`, one line | sends each intent SwiftUI hands the scene into the flow `appIntent`, whole | a node, with `.onFlow` |

- **`register` and `inject` are a pair, written by the dependency.**
  They carry the dependency's name after the word.
  `registerPlantStore()` is called in `App.init`, so it runs before
  any scene and on every launch, the one with no scene included. It
  opens nothing. It hands Apple one provider for each contract, and
  Apple calls a provider when an intent asks for that contract.
  `injectPlantStore()` is in `body`, where the tree gets its values,
  as in every app of this method. Neither takes anything from the
  other, and neither takes a parameter.
- **The root names no container.** The store's package opens it. The
  root imports no SwiftData and writes no `try`.
- **`redirect` is the modifier of one dependency,
  `redirectSceneIntents()`.** That dependency hears the system for
  the app, as the one for `.onOpenURL` does. It names each intent the
  scene receives and sends it into the flow. It sets no value in the
  environment, so its word is `redirect` and not `inject`.
- **No file checks the platform.** Apple hands an intent to the scene
  on iOS, and has neither the protocol nor the modifier on the Mac.
  What exists on iOS only is in that one dependency, a package only
  the app target links, so it is built for iOS and for nothing else.
  The layer, `AppCore`, and the store still build for the Mac, where
  the plain tests run, and no file of the app writes `#if`.
- **The order in `body` is the method's.** The `redirect` line and
  the `inject` lines come first and the collectors after them, so each
  sits inside every collector and can call the flow.

## Where each part lives

| Module | What it holds |
|---|---|
| `DataCoupling`, the layer | the entity, its query, every intent, the contracts they call, the flow `appIntent`, and the plain tests of the query and the intents |
| `AppCore` | the features. A node that reacts to an intent listens to the flow |
| a dependency whose contract an intent or a query reads, the store | a `register` function beside its `inject`, and the structs both build their live values from |
| the dependency that hears the scene, `SceneIntents` | for each intent the scene receives, its conformance to Apple's `TargetContentProvidingIntent` and its line in the `redirect` modifier |
| the app target | the `register` lines in `App.init`, the `redirect` line, the `inject` lines, and the collector in `body`, the list of the layer's intents, the App Shortcuts |

- **The entity, its query, and the intents are at the data level.**
  The example keeps them in the layer, in a folder `Intents/`, and the
  layer imports AppIntents. A module of their own at the layer's
  level, which sees the layer and is seen by every dependency and by
  `AppCore`, is the other place the owner allows. It was not built.
- **The layer's rule has one exception.** The layer holds no
  behavior. Apple's protocols require methods of these types, a
  query's `entities(for:)` and an intent's `perform()`, and a type's
  conformance is declared with the type. So those methods are written
  in the layer. Each calls contracts of the layer and has a plain
  test, which makes the layer's test target the one place the layer is
  tested.
- **The reason is the module graph.** A dependency sees the layer and
  not `AppCore`. A Spotlight dependency that saw only the layer and
  called `CSSearchableIndex.default().indexAppEntities(plants)`
  compiled with the entity's conformance in the layer. With the
  conformance in `AppCore` the compiler refused it, since the entity
  was not an `IndexedEntity` where the dependency could see it.
- **`AppCore` is for the features, built top-down.** It holds no
  intent, no entity, and no query. A feature that reacts to an intent
  listens to the flow, as it listens to any flow.
- **The method is the intent's rule.** In the example
  `WaterPlantIntent.perform()` calls `dbService.water(plant.id)`,
  which says what receiving this intent means in this app. The store
  knows how to water a plant. The intent chooses to. If watering
  gains a precondition, or two outcomes, the intent checks and chooses
  in its `perform()`, where it is tested, and the store's closure
  stays as it was.
- **The whole intent travels.** The flow is typed
  `(any AppIntent) -> Void`, Apple's protocol. A listener takes its
  own type with `as?`.
- **A dependency declares no type of the app.** The store constructs
  `PlantEntity` values and the live values of the contracts. The
  fetch and the save are there and nowhere else.

## The example

A garden. `OpenPlantIntent` opens the app on a plant, and
`WaterPlantIntent` waters a plant with no screen. The plants are kept
in SwiftData.

### The layer

```swift
// Models/Plant.swift
import SwiftData

@Model
public final class Plant {
    public var id: String = ""
    public var name: String = ""
    public var waterings: Int = 0

    public init(id: String = "", name: String = "", waterings: Int = 0) {
        self.id = id
        self.name = name
        self.waterings = waterings
    }
}

// Values/PlantNotFound.swift
/// The store was asked to change a plant it does not hold.
public struct PlantNotFound: Error {
    public let id: String

    public init(id: String) {
        self.id = id
    }
}

// Services/DbService.swift
import SwiftUI

/// The store's writes. Views read it from the environment, intents from `@Dependency`,
/// which takes a `Sendable` value, so the struct says so and its closure is typed `@MainActor`.
@Flowable
public struct DbService: Sendable {
    public var water: @MainActor (_ plantID: String) throws -> Void = { _ in }
}

public extension EnvironmentValues {
    @Entry var dbService = DbService()
}

// Services/StoreFailure.swift
import SwiftUI

public extension EnvironmentValues {
    /// Why the store did not open, set by the dependency that opens it. `nil` while it is open.
    @Entry var storeFailure: (any Error)? = nil
}

// Services/QueryService.swift
import SwiftData
import SwiftUI

/// The store's reads, asked by a view.
@LazyQueries
public struct QueryService {
    public var plants: () -> LazyQuery<Plant, [Plant]>
}

public extension EnvironmentValues {
    @Entry var queryService = QueryService.defaultQueries
}

// Services/PlantEntities.swift
/// The store's answers for `PlantQuery`. The system calls that query with no view,
/// so the query service, which only `QueryView` reads, cannot serve it.
@Flowable
public struct PlantEntities: Sendable {
    public var withIDs: @MainActor (_ ids: [String]) throws -> [PlantEntity] = { _ in [] }
    public var suggested: @MainActor () throws -> [PlantEntity] = { [] }
}

// Intents/PlantEntity.swift
import AppIntents

/// A plant as the system refers to it. It holds the plant's id and a way to the store,
/// and reads the plant when a property is asked for, so no field is copied into it.
public struct PlantEntity: AppEntity {
    public static let typeDisplayRepresentation: TypeDisplayRepresentation = "Plant"
    public static let defaultQuery = PlantQuery()
    public let id: String
    let withPlant: @Sendable (_ read: (Plant) -> Void) -> Void

    @ComputedProperty public var name: String { value(\.name) ?? "" }
    @ComputedProperty public var waterings: Int { value(\.waterings) ?? 0 }
    public var displayRepresentation: DisplayRepresentation { DisplayRepresentation(title: "\(name)") }

    public init(id: String, withPlant: @escaping @Sendable (_ read: (Plant) -> Void) -> Void) {
        self.id = id
        self.withPlant = withPlant
    }

    private func value<Value>(_ keyPath: KeyPath<Plant, Value>) -> Value? {
        var value: Value?
        withPlant { value = $0[keyPath: keyPath] }
        return value
    }
}

/// Apple requires a query type of an entity. The system asks it with no view.
/// Each answer is one call to a contract.
public struct PlantQuery: EntityQuery {
    @Dependency var plantEntities: PlantEntities

    public init() {}

    @MainActor public func entities(for identifiers: [String]) async throws -> [PlantEntity] {
        try plantEntities.withIDs(identifiers)
    }

    @MainActor public func suggestedEntities() async throws -> [PlantEntity] {
        try plantEntities.suggested()
    }
}

// Intents/OpenPlantIntent.swift
import AppIntents

/// Opens the app on a plant. It is data, and `perform()` is Apple's.
public struct OpenPlantIntent: OpenIntent {
    public static let title: LocalizedStringResource = "Open Plant"
    @Parameter(title: "Plant") public var target: PlantEntity

    public init() {}
}

// Intents/WaterPlantIntent.swift
import AppIntents

/// Works with no screen. What it does is its rule, one call to a contract.
public struct WaterPlantIntent: AppIntent {
    public static let title: LocalizedStringResource = "Water Plant"
    public static let supportedModes: IntentModes = .background
    @Parameter(title: "Plant") public var plant: PlantEntity
    @Dependency var dbService: DbService

    public init() {}

    @MainActor public func perform() async throws -> some IntentResult {
        try dbService.water(plant.id)
        return .result()
    }
}

// Intents/AppIntentFlow.swift
import AppIntents
import SwiftUI

extension EnvironmentValues {
    /// An intent the system hands to the scene, whole.
    @FlowUp public var appIntent: (any AppIntent) -> Void
}

/// Names the layer's entity and intents to the app target, which lists it for the system.
public struct DataCouplingIntents: AppIntentsPackage {}
```

### AppCore

```swift
// Garden/Garden.swift. The node that owns the state the opening writes.
import AppIntents
import SwiftUI

@Shell
public struct Garden: View {
    @Environment(\.queryService) private var queryService: QueryService
    @Environment(\.storeFailure) private var storeFailure: (any Error)?
    @State private var opened: String? = nil

    public init() {}

    public var body: some View {
        if let storeFailure {
            // The store did not open. The failure is shown in place of the app.
            ContentUnavailableView("The garden could not be opened", systemImage: "externaldrive.badge.xmark", description: Text(storeFailure.localizedDescription))
        } else {
            QueryView(queryService.plants()) { $plants in
                GardenCore(plants: plants, opened: opened)
            }
            .onFlow(\.appIntent) { intent in
                if let open = intent as? OpenPlantIntent { opened = open.target.id }
            }
        }
    }
}

struct GardenCore: View {
    let plants: [Plant]
    let opened: String?

    var body: some View {
        List(plants, id: \.id) { plant in
            Text(verbatim: "\(plant.name) \(plant.waterings)")
        }
        .safeAreaInset(edge: .top) {
            Text(verbatim: "opened \(opened ?? "nothing")").accessibilityIdentifier("opened")
        }
    }
}

// Garden/GardenScenario.swift
import AppIntents
import SwiftUI

/// The system's part is a button that calls the flow with an intent built by hand.
struct GardenScenario: View {
    var body: some View {
        VStack {
            Garden.Core()
            SystemControls()
        }
        .environment(\.queryService.plants) { .result([Plant(id: "fern", name: "Fern")]) }
        .collectFlow(\.appIntent)
    }
}

private struct SystemControls: View {
    @Environment(\.appIntent) private var appIntent

    var body: some View {
        Button("open fern") {
            let intent = OpenPlantIntent()
            intent.target = PlantEntity(id: "fern") { $0(Plant(id: "fern", name: "Fern")) }
            appIntent(intent)
        }
    }
}
```

### The store

```swift
// Packages/Dependencies/PlantStore/Sources/PlantStore/PlantStore.swift
import AppIntents
import DataCoupling
import SwiftData
import SwiftUI

// MARK: For views

public extension View {
    /// For views. Opens the store and sets `dbService` and `queryService` over it.
    /// A store that does not open sets `storeFailure` and nothing else.
    func injectPlantStore() -> some View {
        modifier(PlantStoreInjector())
    }
}

struct PlantStoreInjector: ViewModifier {
    /// The store, or why it did not open. The runtime builds it once.
    @State private var opened: Result<ModelContainer, any Error> = Result { try ModelContainer(for: Plant.self) }

    func body(content: Content) -> some View {
        switch opened {
        case .success(let container):
            content
                .modifier(PlantStoreWrites())
                .environment(\.queryService, QueryService(plants: { Query(allPlants()) }))
                .modelContainer(container)
        case .failure(let error):
            content.environment(\.storeFailure, error)
        }
    }
}

/// Reads the context the injector put in the environment, so it sits inside `.modelContainer`.
struct PlantStoreWrites: ViewModifier {
    @Environment(\.modelContext) private var context

    func body(content: Content) -> some View {
        content.environment(\.dbService, PlantWrites(context: context).dbService)
    }
}

// MARK: For intents

/// For intents. Apple calls a provider when an intent asks for the contract. A provider
/// throws, so the store is opened there with a plain `try`, and what it throws reaches
/// the system.
public func registerPlantStore() {
    AppDependencyManager.shared.add { try await IntentStore().dbService }
    AppDependencyManager.shared.add { try await IntentStore().plantEntities }
}

/// An intent can run with no scene, so no environment holds a context for it.
/// This opens the store for an intent, and that is all it is for.
@MainActor struct IntentStore {
    let container: ModelContainer

    init() throws {
        container = try ModelContainer(for: Plant.self)
    }

    var dbService: DbService { PlantWrites(context: ModelContext(container)).dbService }
    var plantEntities: PlantEntities { PlantReads(container: container).plantEntities }
}

// MARK: The live values

/// The store's writes over one context. Its method becomes the contract's closure,
/// which is typed `@MainActor`, so the struct is on the main actor.
@MainActor struct PlantWrites {
    let context: ModelContext

    func water(_ id: String) throws {
        guard let plant = try context.fetch(plants(ids: [id])).first else { throw PlantNotFound(id: id) }
        plant.waterings += 1
        try context.save()
    }

    var dbService: DbService { DbService(water: water) }
}

/// The store's answers for the entity's query, over one container.
@MainActor struct PlantReads {
    let container: ModelContainer

    func withIDs(_ ids: [String]) throws -> [PlantEntity] {
        try container.mainContext.fetch(plants(ids: ids)).map(entity)
    }

    func suggested() throws -> [PlantEntity] {
        try container.mainContext.fetch(allPlants()).map(entity)
    }

    var plantEntities: PlantEntities { PlantEntities(withIDs: withIDs, suggested: suggested) }

    private func entity(_ plant: Plant) -> PlantEntity {
        PlantEntity(id: plant.id, withPlant: StoredPlant(container: container, id: plant.id).read)
    }
}

/// One plant's way to the store, which its entity holds. Each read opens a context of its
/// own, since the system asks for a property on a thread of its own. A property's getter
/// cannot throw, so a read that fails answers nothing.
struct StoredPlant {
    let container: ModelContainer
    let id: String

    func read(_ read: (Plant) -> Void) {
        let context = ModelContext(container)
        if let plant = try? context.fetch(plants(ids: [id])).first { read(plant) }
    }
}

// MARK: The query expressions, the store's knowledge, written once

func plants(ids: [String]) -> FetchDescriptor<Plant> {
    FetchDescriptor(predicate: #Predicate { ids.contains($0.id) })
}

func allPlants() -> FetchDescriptor<Plant> {
    FetchDescriptor(sortBy: [SortDescriptor(\Plant.name)])
}
```

### The dependency that hears the scene

```swift
// Packages/Dependencies/SceneIntents/Sources/SceneIntents/SceneIntents.swift
import AppIntents
import DataCoupling
import SwiftUI

/// The intents SwiftUI hands to the scene. Apple offers that on iOS, so this package is built for iOS.
extension OpenPlantIntent: @retroactive TargetContentProvidingIntent {}

public extension View {
    /// Sends each intent SwiftUI hands the scene into `appIntent`, whole.
    func redirectSceneIntents() -> some View {
        modifier(SceneIntentsRedirector())
    }
}

struct SceneIntentsRedirector: ViewModifier {
    @Environment(\.appIntent) private var appIntent

    func body(content: Content) -> some View {
        content
            .onAppIntentExecution(OpenPlantIntent.self) { appIntent($0) }
    }
}
```

Its manifest names iOS as its one platform, and only the app target
links it.

### The root

```swift
// App/GardenApp/GardenApp.swift
import AppCore
import AppIntents
import PlantStore
import SceneIntents
import SwiftUI

@main
struct GardenApp: App {
    init() {
        registerPlantStore()
        GardenShortcuts.updateAppShortcutParameters()
    }

    var body: some Scene {
        WindowGroup {
            Garden()
                .redirectSceneIntents()
                .injectPlantStore()
                .collectFlow(\.appIntent)
        }
    }
}

/// Lists the layer's entity and intents for the system.
struct GardenIntents: AppIntentsPackage {
    static var includedPackages: [any AppIntentsPackage.Type] { [DataCouplingIntents.self] }
}

/// The phrases Siri and Spotlight offer.
struct GardenShortcuts: AppShortcutsProvider {
    static var appShortcuts: [AppShortcut] {
        AppShortcut(intent: OpenPlantIntent(), phrases: ["Open \(\.$target) in \(.applicationName)"], shortTitle: "Open Plant", systemImageName: "leaf")
    }
}
```

The root reads top to bottom with nothing to open and no error to
handle. `App.init` has one `register` line for each dependency an
intent reads. `body` has the `redirect` line, one `inject` line for
each dependency, and after them the collector. The app target's
scene manifest sets `UIApplicationSupportsMultipleScenes` to `YES`.

## An intent that opens the app

It is data, and the handling is a node.

- **The intent in the layer is an `OpenIntent` and no more.**
  `OpenIntent` gives it a `perform()` of Apple's. An intent that is
  not an `OpenIntent` writes one that returns `.result()` and does
  nothing, and declares `supportedModes` `.foreground`.
- **The dependency declares that the scene receives it.** Apple's
  protocol for that is `TargetContentProvidingIntent`, and the
  conformance is one line in `SceneIntents`. It is marked
  `@retroactive`, the word Swift asks for where a module conforms a
  type of another module to a protocol of a third. The conformances
  every platform has are declared with the type, in the layer. This
  one exists on iOS only, and the one module that reads it is the one
  that declares it.
- **SwiftUI hands the intent to `.onAppIntentExecution` before the app
  comes forward.** It is a modifier the system fires, like
  `.onOpenURL`, so it is written in one place, the dependency's
  `redirect` modifier, and it only sends the intent, whole, into
  `appIntent`. Run from Spotlight as an App Shortcut, the intent
  reached the listener in every run in which Spotlight ran it, two
  from the background and seven from a cold launch, with the plant
  that was chosen. An intent that is not an `OpenIntent` reached it
  nine of nine.
- **The intent arrives once.** A listener that counted heard it once
  per run, and two runs in a row counted one and then two. Apple's
  WWDC25 session says every view that carries the modifier for the
  same intent is called, so a node does not carry
  `.onAppIntentExecution` itself. A node listens to the flow, which
  its scenario can call.
- **One flow carries every intent.** `appIntent` is `(any AppIntent)
  -> Void`, as `deeplink` carries every URL. The root collects it
  once, however many intents there are. Each listener takes its own
  type with `as?` and reads what it uses where it uses it,
  `open.target.id`.
- **The dependency has two lines per intent**, the conformance and
  the line in the modifier. Apple's modifier takes one intent type.
  There is no `switch` and no flow per intent.
- **The scene manifest declares multiple scenes.** Apple's
  documentation asks for `UIApplicationSupportsMultipleScenes` set to
  `YES` wherever an intent is handed to a scene, also in an app of one
  window, and the measured app had it. With the key set to false the
  intent was delivered too, one run from a cold launch and one from
  the background, which is no reason to leave out what Apple asks
  for. `handlesExternalEvents` was not needed with one window.
  Apple's documentation uses it to choose the window in an app of
  several, which was not measured.

## An intent with no screen

It reads a contract with `@Dependency` and calls it. The contract is
the one the tree reads, `dbService`, the same struct of closures.

- **The root registers the contract before any scene.** A
  dependency whose contract an intent or an entity's query reads has
  a second public function beside `inject`, named `register` and the
  dependency's own name. It adds each such contract to
  `AppDependencyManager`, which is to an intent what the environment
  is to a view, one `add` line for each contract. The app target
  writes no line that names the manager. The `App` calls `register`
  in its `init`. A value registered from a view is too late, since no
  view is built in that launch, and Apple's skill says that reading a
  dependency nobody registered stops the process.
- **The store is opened inside Apple's provider.** `add` takes a
  closure that is `async throws`, a provider, and Apple calls it when
  an intent asks for the contract. The provider opens the store with
  a plain `try` and builds the live value. So `register` opens
  nothing, `App.init` handles no error, and no `try?`, `try!`, or
  `Result` is written for it. Apple called each provider once in a
  process, at the first intent that read its contract, and three runs
  of the intent used that one value.
- **A store that does not open fails the intent.** A provider that
  threw handed its error, as it was thrown, to whoever ran the
  intent, and the app stayed on screen as it was. Nothing at the root
  sees the error and nothing drops it.
- **A store that does not open is shown to the views.** The injector
  keeps the outcome of the open as its state. Where the store did not
  open it sets `storeFailure`, the error as it was thrown, and
  nothing else, and `Garden` shows it in place of the list (the
  data-coupling skill). So neither side of the store drops the
  failure.
- **The live value is a struct over its ingredient.** `PlantWrites`
  holds a model context and has the write as a method, and the
  contract is projected from it, `dbService`. The injector builds it
  over the context of the container it opened. An intent has no
  environment, so `IntentStore` opens a container and builds the same
  struct over a context of it. The write is written once, and no
  function takes the context as a parameter to build the contract
  (the data-coupling skill).
- **A context made from a container keeps it.**
  `ModelContext(container)` held its container for as long as the
  context lived, so `IntentStore` is used in one expression and
  dropped. A container's own `mainContext` does not keep it. Used
  after the container was released, it stopped the process.
- **The views and the intents open the store apart.** The views use
  the container the injector opened and keeps as its state, which
  does not exist when an intent runs with no scene. Each contract an
  intent reads has a container of its own, opened by its provider.
  They are over one store on disk.
- **The write saves.** A record inserted with no scene and left to
  autosave was gone after the process ended. The same insert followed
  by `context.save()` was there at the next launch.
- **The tree sees the write.** A count an intent wrote was on screen
  at once with the app in front, and it was on screen when the app
  came forward after a write made in the background. An intent and
  the view wrote the same record in turn, five writes through the two
  containers, each was on screen at once, and none was lost.
- **`perform()` and a query's methods are `@MainActor`.** The
  closures of the contract they call are typed `@MainActor`, and
  Apple's methods are on no actor.
- **A contract an intent reads is `Sendable`, with each closure typed
  `@MainActor`.** `@Dependency` takes a `Sendable` value, and no
  package sets a default isolation, so the struct says both. The word
  alone was refused by the compiler, since a plain closure is not
  `Sendable`. The typed closures alone were refused, since a public
  struct is `Sendable` only where it says so. The live value behind
  such a contract is marked `@MainActor`, since its methods become
  those closures, and so is the struct that opens the store for an
  intent. A test sets the contract with a closure written in place
  and is marked `@MainActor` itself. A contract no intent reads has
  none of this.
- **A closure either does or answers.** `dbService.water` returns
  nothing.
- **Watering fails when the plant is gone, so `water` throws.** A
  shortcut can name a plant that is deleted before the write. The
  store throws `PlantNotFound` and does not return as if it had
  watered, and `perform()` throws on what the contract threw. Apple's
  skill says the system shows a generic failure unless the error
  states its own message. Where the user must read one, the intent
  throws an error of its own that holds the original and states the
  message.

## The entity and its query

An entity is the system's reference to a record. The system keeps its
id and hands it back to the entity's query, which builds the entity
again from the store.

- **The entity is declared in the layer with its conformance.** The
  system reads an entity on no actor, and a struct of the layer is on
  none.
- **The entity holds a reference to the store and copies no field.**
  It stores the record's id and a closure, `withPlant`, that hands the
  record to a reader. Each property the system can see is a
  `@ComputedProperty` that reads the record through it when asked.
  So the entity is not a second, smaller copy of the model, and it
  cannot go stale. An entity built before a watering read the new
  count after it.
- **Whoever builds the entity hands it the way to the store.** Apple's
  skill says the framework does not prepare `@Dependency` on an
  entity, so the store's dependency passes it to the entity's
  initializer. It is the `read` method of a struct that holds the
  container and the record's id, `StoredPlant`. A scenario and a test
  pass a closure that hands over a
  model built from literals,
  `PlantEntity(id: "fern") { $0(Plant(id: "fern", name: "Fern")) }`.
- **Each read is a fetch in a context of its own.** The system read
  the entity's properties 195 times in nine runs, each time on a
  thread that was not the main one. A read on that thread cannot use the container's
  main context, so `StoredPlant.read` opens a `ModelContext` over the
  container and fetches the record by its id. The model is handed to
  the reader inside the call, while that context is alive.
- **A read that fails is an empty value.** Apple's getter cannot
  throw, so the store's read is written with `try?`, and a record
  that is gone reads as an empty name and a count of zero. That is
  the one place this skill drops an error, and the getter leaves no
  other.
- **The count of fetches is the cost.** One answer of the query is
  one fetch for all its records, and after it each property read is
  one more. Apple's skill asks that `suggestedEntities()` answer a
  bounded list, which also bounds these reads.
- **An entity cannot hold a SwiftData model.** An entity is
  `Sendable` and a `@Model` class is not, and the compiler refused
  it. That is why the reference is a closure and not the record.
- **A model that is a plain value is held whole.** Where the model is
  a `Sendable` struct, a record decoded from a backend, the entity
  stores it, `let book: Book`, and each `@ComputedProperty` reads a
  field of it, `book.title`. That is the form of Apple's WWDC25
  example. It compiled here and Apple's metadata listed its
  properties. It was not run.
- **Only a wrapped property is visible to the system.** Apple's skill
  says a plain `var` is not. Apple's extracted metadata listed `name`
  and `waterings` for the entity, the two `@ComputedProperty`
  members.
- **The query reads the store through a contract of answers,
  `PlantEntities`.** The system calls it with no view, and the query
  service only answers inside `QueryView`. The fetch descriptors
  behind it are the functions the query service is built over, so a
  query expression is still written once. Its live value is a struct
  over the container, `PlantReads`, registered in `App.init` with the
  store's writes. That holds for an
  intent that opens the app too, since the system ran the query for
  its entity before the first `body`.
- **A plant that is gone is left out of the answer.** Apple's
  documentation says the system skips an identifier with no matching
  entity, so the answer can hold fewer plants than were asked for.
  The query does not throw for it. The write does.

## What adding one costs

| Adding | Where it is written |
|---|---|
| an intent that opens the app | the intent in the layer, two lines in the dependency that hears the scene, one `as?` line in the node that listens |
| an intent with no screen | the intent in the layer, and a closure in a contract where none fits |
| an entity | the entity and its query in the layer, its answers in the store |
| a property the system can see | one `@ComputedProperty` line in the entity |
| a contract an intent or a query reads | one `add` line in its dependency's `register` function, and the `register` line in `App.init` if the dependency has none yet |
| an App Shortcut | one `AppShortcut` in the app target's provider |

The root's `body` does not change for an intent. The flow is
collected once, and the `redirect` line is written once.

## Test: the log, as for any node

**An intent is built by hand, its dependencies are assigned, and
`perform()` is called.** `@Parameter` and `@Dependency` both take an
assignment. Nothing of the system runs. These are plain tests in the
layer's test target, run with `swift test` on the Mac.

```swift
// Packages/DataCoupling/Tests/DataCouplingTests/IntentTests.swift
import AppIntents
@testable import DataCoupling
import Testing

private func fern() -> PlantEntity {
    PlantEntity(id: "fern") { $0(Plant(id: "fern", name: "Fern")) }
}

@Test @MainActor func wateringIsOneCall() async throws {
    var log: [String] = []
    let intent = WaterPlantIntent()
    intent.plant = fern()
    intent.dbService = DbService(water: { log.append("dbService.water \($0)") })

    _ = try await intent.perform()

    #expect(log == ["dbService.water fern"])
}

@Test @MainActor func wateringThrowsWhatTheStoreThrew() async throws {
    var log: [String] = []
    let intent = WaterPlantIntent()
    intent.plant = fern()
    intent.dbService = DbService(water: {
        log.append("dbService.water \($0)")
        throw PlantNotFound(id: "the store's own error")
    })

    let thrown = await #expect(throws: PlantNotFound.self) { _ = try await intent.perform() }

    #expect(log == ["dbService.water fern"])
    #expect(thrown?.id == "the store's own error")
}

@Test @MainActor func queryAsksTheContract() async throws {
    var log: [String] = []
    let query = PlantQuery()
    query.plantEntities = PlantEntities(withIDs: { ids in
        log.append("plantEntities.withIDs \(ids)")
        return [fern()]
    })

    let entities = try await query.entities(for: ["fern"])

    #expect(log == ["plantEntities.withIDs [\"fern\"]"])
    #expect(entities.map(\.name) == ["Fern"])
}
```

- **A dependency left unassigned traps.** `perform()` called on an
  intent built by hand stopped the process inside the dependency's
  getter, though the value had been registered at launch. The
  registry serves an intent the system runs. A test assigns every
  dependency the intent reads.
- **The node that listens is tested by its scenario and its log**,
  as any node that listens to a flow. `Garden` is cut with `@Shell`,
  so its own `opened` logs each write. The scenario hosts
  `Garden.Core()`, applies the collector, and a control below it
  calls the flow with an intent built by hand. The test taps it twice
  and reads two writes, which the text on screen could not tell from
  one. The host and the bundle are the ones every app of the method
  has.

```swift
// Packages/AppCore/Sources/AppCore/TestScenario.swift
import SwiftUI

/// Every hosted scenario, one case per scenario view.
public enum TestScenario: Codable {
    case gardenOpens
}

extension TestScenario: View {
    public var body: some View {
        switch self {
        case .gardenOpens: GardenScenario()
        }
    }
}

// App/UITests/GardenUITests.swift
import AppCore
import CoreFlowUITesting
import XCTest

final class GardenUITests: XCTestCase {
    @MainActor func testAnOpeningIntentWritesThePlantItNames() {
        let app = XCUIApplication.launch(TestScenario.gardenOpens)

        app.buttons["open fern"].tapOrClick()
        app.buttons["open fern"].tapOrClick()

        let names = #"["opened","opened"]"#
        XCTAssertTrue(app.logElement.waitUntil(\.label, equals: names, timeout: 5), app.logElement.label)
        XCTAssertEqual(app.logElement.logValues, [#"Optional("fern")"#, #"Optional("fern")"#])
    }
}
```

- **The store's part is the store's test.** `PlantWrites` and
  `PlantReads` are built over a seeded in-memory container in the
  dependency's own test target and their methods are called, the
  write, the plant that is gone, the answers, an entity that reads
  the new count after a write, and a context that keeps its
  container.
- **The boundary is tested once, the way the system runs it.** That
  test is a UI test whose application is the app itself, not the test
  host, and the build is signed. An unsigned app was refused.
  - An intent with no screen is run with Apple's `AppIntentsTesting`,
    `definitions.intents["WaterPlantIntent"].makeIntent(plant: fern).run()`,
    from a cold launch, and the test asserts what the app shows at
    the next launch.
  - An intent that opens the app is run from Spotlight, as an App
    Shortcut, and the test waits for the screen to show what the
    listener wrote. `AppIntentsTesting` runs such an intent's
    `perform()` and does not hand the intent to the scene, from a cold
    launch, the background, or the foreground, so it cannot test the
    delivery.

## Another process

This passage rests on Apple's documentation and was not measured. An
intent is run in the process that hosts it, the app or an extension.
A widget's button can run its intent in the widget's process. No
`App` is built there, so nothing this file registers exists there. An
intent that reads the app's contracts is run in the app. Apple's
`allowedExecutionTargets`, from iOS 27, names the app's process for
it. An extension that runs intents of its own is a root of its own,
and registers what those intents read. It sees the intents and the
entity through the layer, with no feature of `AppCore`.
