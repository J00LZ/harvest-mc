# Introduction

Woo Rust! 🦀

Anyways welcome to our short masterclass where we will teach you a bit about Rust.

I think the most important thing you can take away from this masterclass is that Rust is a nice language, but not a Swiss army knife that provides a solution for everything you want.[^swiss]

All jokes aside Rust is a pretty fun language due to the "weird" features it brings when compared to C/C++, most notably explicit [ownership](./ownership/chapter.md) and variable [lifetimes](./lifetimes/chapter.md). These two features together make Rust a memory safe[^unsafe] language, and since it's compiled to machine code it's very fast as well!


[^swiss]: we're ignoring the fact that there's a library for just about everything now, just because you _can_ use Rust does not mean you _should_
[^unsafe]: don't worry, we'll also talk about [unsafe](./unsafe/chapter.md) Rust