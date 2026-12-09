# Extend Property Wrappers to Function and Closure Parameters

- Author: Holly Borla and Filip Sakel
- Published: Swift Evolution proposal SE-0293, implemented in Swift 5.5
- Link: https://github.com/swiftlang/swift-evolution/blob/main/proposals/0293-extend-property-wrappers-to-function-and-closure-parameters.md
- Cited by: the article "The Only Proper Way to Use SwiftData Query", in its text and not in its list of references
- Read: the text itself, at the link
- Kept here: four excerpts

## What it is cited for

The query article cites it for the `$items in` of a `QueryView`, a
property wrapper on a closure parameter. The closure is handed the
projected value, and inside it the name without the `$` reads the
wrapped one.

## Excerpts

"Introduction".

> Property Wrappers were [introduced in Swift
> 5.1](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0258-property-wrappers.md),
> and have since become a popular mechanism for abstracting away common
> accessor patterns for properties. Currently, applying a property
> wrapper is solely permitted on local variables and type properties.
> However, with increasing adoption, demand for extending _where_
> property wrappers can be applied has emerged. This proposal aims to
> extend property wrappers to function and closure parameters.

"Closures", in the detailed design.

> Property wrappers can be attached to closure parameter declarations in
> the closure expression. Property-wrapper attributes are not propagated
> through the type system, so a given closure can only be passed either
> a wrapped value or a projected value. Because of this, closures
> parameters do not distinguish between implementation-detail and API
> property wrappers; all property wrappers will be initialized from the
> appropriate argument in the order they appear in the parameter list
> before the closure body is executed.

The same section, on a closure that is handed the projected value.

> For closures that take in a projected value, the property-wrapper
> attribute is not necessary if the backing property wrapper and the
> projected value have the same type, such as the
> [`@Binding`](https://developer.apple.com/documentation/swiftui/binding)
> property wrapper from SwiftUI. If `Binding` implemented
> `init(projectedValue:)`, it could be used as a property-wrapper
> attribute on closure parameters without explicitly writing the
> attribute:

Its example.

```
let useBinding: (Binding<Int>) -> Void = { $value in
  ...
}
```
