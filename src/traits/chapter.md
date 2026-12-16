# Traits
A trait definition looks a lot like an interface in Java or Typescript. Which makes sense since they work the same way, you define a mandatory structure that you can then reuse for different types.

## `impl`ementing traits
{{#playground impl.rs editable}}

> [!EXERCISE]
> Add a new implementation for `Foo` and make it do something different

## `Display` and `Debug`
The `Display` and `Debug` traits are used to convert types to text.

To call the display trait, you can use `{}` to refer to an argument of the `println!()` macro. You can be more specific by using `{0}` for the first argument after the formatting string. Next to this you can add specifiers to it as well, for this you first have to seperate out the argument and the specifier with a colon, and then write down a specifier. For the `Debug` trait for example you'd use the `?` specifier, resulting in `{:?}` (or `{0:?}` if you want to be overly specific). Debug is a trait that's easily used to print information about a `struct` or `enum`, it should normally print the entire contents of the struct, but this can be changed by implementing it in a different way of course.

{{#playground traits.rs editable}}

The `println!()` macro can do a lot more magic as well, such as formatting numbers in hexadecimal, octal or binary[^formatting_traits].

[^formatting_traits]: This is actually done by the `UpperHex` and `LowerHex`, `Octal` and `Binary` traits

> [!EXERCISE]
> Make the number display in Hexadecimal (`x` or `X`), Octal (`o`) or Binary.
> Remember that it's a specifier we're talking about
>
> bonus: make it display all three options with just one argument

## Converting `From` and `Into` things
Converting between things is normally done with the `From` and `Into` traits. Or with the `TryFrom` and `TryInto` traits if the conversion can fail.

Normally you'd only define an `impl From<X> for Y` for your code, since you get an automatic `Into<Y> for X` out of it as well.

{{#playground from_into.rs editable}}

> [!EXERCISE]
> Try to implement `From<B> for A` and use it as well

## `derive`ing traits
Some traits can be automatically implemented for your `struct`s and `enum`s. This does tend to have the requirement that all fields in your `struct` or `enum` implement the trait as well, and that a macro is defined that can do the automatic imlementation.

For example our `Debug` trait can be automatically `derive`d if all items in the `struct` implement `Debug` as well.

{{#playground derive.rs editable}}

> [!EXERCISE]
> Try to make the `derive` fail. And then fix it. (you may need a second struct for this)