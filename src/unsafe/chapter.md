# Unsafe Rust
> Safety is a suggestion, we can ignore it.

Normal Rust is quite safe, since we have explicit ownership and borrowing to ensure that you can't break anything.

Unsafe Rust throws out some of the guardrails.

## Unions
Unions are enums but without the marker that specifies which type it is. This allows us to do some implicit converting that should really not be allowed.

As an example here we have the fast inverse square root from Quake III arena:

{{#playground q_sqrt.rs editable}}

As you can see we can freely convert between the `i32` and `f32` sides of the union. Please don't use this unless you're talking to C directly... It's kinda cursed.

## Unsafe functions
Sometimes you have a method where you can't guarantee all the requirements of the inputs via the type system. For example you can get the first item of a vec if the vec has more than one item.

These are the kinds of errors that would cause your code to get a CVE if not handled correctly.

{{#playground unsafe_methods.rs editable}}

> [!EXERCISE]
> Make the vec empty and run the code again, ugly error isn't it?

