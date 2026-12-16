# Rust Basics

## Intro
Rust looks a lot like other systems languages, with the biggest difference being that you don't have to explicitly add types to any variable declarations.
(you may know this from TypeScript or modern Java as well)

For example for a simple addition program just writing this is enough:

{{#playground basics.rs editable}}

Like most programming languages we have our classic primitive types: signed and unsigned integers (`i32` and `u32` for example), `bool`eans, `char`acters and floats (`f32`).

Next to this we have references (`&{type}`), which allow you to, well, refer to types and their values.

But like most languages (including English) you probably want to make words out of `char`'s, so we also have `String` and `&str`. The difference between these two will be in [ownership](../ownership/chapter.md)

