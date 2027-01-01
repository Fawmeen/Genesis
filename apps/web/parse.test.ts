import {expect,test} from "vitest";
import {parseList} from "./app/parse";
test("negative and zero values",()=>expect(parseList("-3, 0,9")).toEqual([-3,0,9]));
test("missing value",()=>expect(()=>parseList("1,,3")).toThrow());
